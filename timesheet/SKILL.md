---
name: timesheet
version: 4.2.0
description: |
  Proposes timesheet entries in the Clockify format for a day, a week, or a custom range.
  Asks the user what to base the proposal on: the Claude Code and omp conversations of the period,
  the git changes of the repos worked on, the tracker stories commented in the period, the entries
  already loaded in Clockify, or a combination. Reads the user's personal rules (hours per weekday,
  working window, fixed meetings, project and tag mapping, exclusions) from memory. Breaks the work
  into timed entries of max 3 hours per day, with project and tag, completing each day's target and
  skipping what is already loaded. Writes to Clockify only after the user approves the days,
  through a loader that validates and dry-runs first. Supports English and
  Spanish and matches the tone of existing Clockify entries (action noun + subject + detail).
trigger: /timesheet
allowed-tools:
  - Bash
  - Read
  - Glob
  - Grep
  - AskUserQuestion
---

# Timesheet Report Generator

You are proposing timesheet entries for the hours the user can log in their time tracking system. The skill hands the user a proposal per day to review; it writes to Clockify only in Step 7, after the user approves. Follow every step in order.

## Usage

```
/timesheet                         # today, asks for sources
/timesheet week                    # Monday to today
/timesheet 2026-03-02 2026-03-04   # explicit range
/timesheet yesterday english
```

---

## Step 0 — Parse arguments and ask what is missing

Extract from the invocation whatever the user already said:

- **Period**: `today` (default), `yesterday`, `week` (Monday to today), or an explicit date/range
- **Sources**: where the hours come from (see below)
- **Language**: `english` or `spanish` (default: `spanish`)

**Sources:**

| Source | What it covers |
|--------|----------------|
| `conversations` | Claude Code and omp sessions of the period: what was asked, analyzed, tested, written |
| `changes` | Commits of the period (and uncommitted changes) in every repo the sessions worked in |
| `stories` | Tracker stories (Jira, Asana) the user commented or updated in the period, through the tracker MCP if one is connected |
| `queries` | Conversations that were questions, support, or analysis with no code edits (answering a colleague, investigating behavior, reading docs) |
| `clockify` | Entries already loaded in Clockify for the period: projects, tags and descriptions in use, and hours already covered |

If the user did not say which sources to use, ask with AskUserQuestion (multi-select, recommend `conversations` + `changes` + `clockify`). If the period is missing, assume today. Do not ask anything else at this step.

---

## Step 1 — Load the user's rules from memory

The skill holds no personal values. Look them up in the user's memory, first in the current project's folder (`~/.claude/projects/<project-dir>/memory/`) and, if nothing is there, across every project (`rg -l -i 'clockify|timesheet' ~/.claude/projects/*/memory/`). Read the matching files and take:

| Rule | Default when memory has nothing |
|------|---------------------------------|
| Target hours per weekday (e.g. `<MON>`: 8.5, `<TUE>`: 8) | 8h Monday to Friday |
| Working window and lunch gap (e.g. 08:30–18:00, lunch 13:00–14:00) | Ask |
| Fixed meetings: name, weekdays, time slot, hours | None |
| Project and tag per kind of work (client billable project, internal non-billable project, meetings tag, support tag, workstream tags) | Take from the period's Clockify entries, else ask |
| Work that is never logged (a project, a repo, a client) | None |
| Unified spelling of product and module names | None |

When a rule is missing and has no default, ask in one AskUserQuestion with every missing item, then save the answers as a `feedback` memory so the question is not asked again, and tell the user where it was saved. Memory always wins over the defaults in this file.

---

## Step 2 — Gather evidence

Resolve the dates first (`YYYY-MM-DD`, local time). Then run what the chosen sources need.

### Conversations and queries

```bash
python3 ~/.claude/skills/timesheet/scripts/sessions.py --from <start> --to <end> --all
```

Use `--all` by default: work spreads across several repos and the skill is usually run from a folder that is not one of them. Use `--cwd <path>` only when the user asks for one repo, and `--prompts <n>` to see more prompts of a long session.

The script reads both Claude Code (`cc`) and omp (`omp`) sessions and prints, per day and session: tool, time window, active minutes (gaps over 10 minutes are not counted), prompt count, number of file edits, branch (Claude Code only), working directory, session title, and the first prompts.

- Sessions with edits are implementation, fixes, or documentation work.
- Sessions with `edits=0` are analysis, review, testing, writing (emails, stories), or queries.
- A long session that spans several topics becomes several entries. Read its prompts with a higher `--prompts` to split it: an email reply, a data check and a plan update in one session are three entries.
- Prompts that are pasted logs or SQL output show the user was testing, not writing code: classify as testing.
- Prompts that paste a draft email or story and ask to correct it are writing work: `Redacción de ...`.
- Skip sessions whose only purpose was this skill, the user's personal environment (editor, terminal, shell setup), or work that memory says is never logged.
- The same work can show up in a `cc` and an `omp` session; count it once.

### Changes

Run in every repo that appears as a session working directory in the period:

```bash
git -C <repo> log --all --since="<start> 00:00" --until="<end> 23:59:59" --author="$(git -C <repo> config user.email)" --pretty=format:"%ad | %h | %s" --date=format:"%Y-%m-%d %H:%M"
git -C <repo> status --short
```

Group by commit date. Uncommitted changes count toward today. A day with sessions but no commits is still valid evidence: use the sessions.

### Stories

When a tracker MCP is connected, search the stories the user commented or updated in the period. Use them to name the work and to confirm what the sessions and commits show, never as a source of hours on their own. Commenting and updating stories is itself the recurring entry `Actualización y seguimiento de tareas`.

Read the comments of the active stories before naming a session's work. A session title or a pasted error can mislead: a connectivity problem being tested can look like a production incident. Never write `producción`, `incidente` or an environment the stories and the user's messages do not confirm.

### Clockify

```bash
python3 ~/.claude/skills/timesheet/scripts/clockify.py --from <start> --to <end>
python3 ~/.claude/skills/timesheet/scripts/clockify.py --catalog
```

The script is read-only. It takes `token`, `workspace` and `user.id` from `~/.clockify-cli.yaml` (and `time-zone`, where `Local` means the system zone) and never prints them. Never copy the key into a command, a file or the output.

- Entries: `GET https://api.clockify.me/api/v1/workspaces/{workspace}/user/{userId}/time-entries` with header `X-Api-Key`, `hydrated=true` (project and tags by name), and `start`/`end` in ISO 8601 UTC covering the local days of the period. Pages of `page-size=200`, incrementing `page` until a page comes back with fewer items.
- `--catalog`: active projects (`/projects?archived=false`) and tags (`/tags?archived=false`), to pick names when the period has no entries yet.
- Output per day: time window, hours, project, tags in brackets, billable, description, and the day total. A running timer shows as `running`.

Only query the period the user asked for. Use the entries to:
- Reuse the project and tag names they already carry.
- Skip work already loaded: same day and same description after normalizing case, accents and spacing (`Revision de logs en QA` matches `Revisión de logs en QA`). A fixed meeting counts as loaded when any entry that day contains its key words.
- Count their hours toward the day's target and keep their time slots free.

---

## Step 3 — Build the entries

Identify logical work units per day, merging what the sources say about the same work (a session and its commits are one entry, not two). A merge, a branch handoff or a deploy request that took minutes is not an entry of its own: fold its time into the technical work it ships.

When the user says a day was off (a holiday, a day off) but work happened that day, move that work to the day the user names, keeping its order.

**Duration:**
- Each entry is **≤ 3 hours**. Split larger efforts into several entries with different subjects (analysis, implementation, testing, corrections, writing).
- Minimum **15 minutes (0.25h)**, in quarter-hour increments.
- Derive hours from evidence: the active time of the session is the floor, then add the work that happened outside the conversation and is visible in the evidence (reading, running tests, meetings mentioned).
- Never report the same work twice across days or sources, and never repeat what Clockify already has.
- Emails and messages about the same topic go in one entry for the whole period, on the day the main one was sent, with the duration memory sets (default 30 minutes). Never one per day for the same thread.
- A chore around a feature (test coverage, merges, a reviewer pass) is not an entry of its own: fold it into the feature work it belongs to.

**Time slots:**
- Every entry has a start and end time inside the working window from memory, outside the lunch gap, with no overlaps with each other or with entries already in Clockify.
- Fixed meetings keep their slot from memory; the rest of the day is laid out around them in the order the evidence shows (session start times, commit times).
- Work done outside the window (a late commit, an evening session) moves into the nearest free slot of the same day. List every moved entry in the summary note so the user can correct it.
- A session entirely outside the window whose work is already covered by another entry that day (story follow-up, a review already logged) adds no hours.
- Overtime: when the evidence shows hours well past the window (a meeting or session that ran into the night), the day goes over its target. Keep the work inside the window as usual and add the extra as entries after the window end (at least 2h when it ran several hours late), each ≤ 3h with its own subject. Say it in the summary note.

**Recurring entries:** entries memory fixes for a weekday (a weekly report at the end of Friday) always go in that day, even when the timesheet is prepared before the task is done; the user does it before closing the week.

**Fixed meetings:** add every meeting from memory on its weekdays, unless Clockify already has it that day or the user says it did not happen. Other meetings (planning, retrospective, a session with the team) only go in when the evidence or the user mentions them.

**Daily target** (hours per weekday from memory, default 8):
1. Add the hours already in Clockify, the fixed meetings and the evidence-based entries.
2. Spread what is missing across that day's evidence-based entries, in quarter hours, keeping each one ≤ 3h. When the cap is reached, add another entry for the same work with a different subject.
3. A day already at its target in Clockify gets no new entries, fixed meetings included.
4. A workday short of its target with no more evidence: do not invent work. Say how many hours are missing and what evidence exists, ask the user what else was done, and offer to hand over the complete days first.
5. Today is proposed with what has happened so far and marked as partial; the user completes it at the end of the day.
6. Weekends only get entries with evidence, and are not completed to a target.

**Project and tag:** apply the mapping from memory. Without one:
- Client work goes to the client project (billable), always with the workstream tag that fits: the ticket's tag when the branch or commit names a ticket, the meetings tag for every meeting, the production-support tag for support and incident work.
- Internal company work (internal sync, internal presentations, company tooling, onboarding guides and team knowledge base articles, vacations) goes to the internal non-billable project, without tag.
- Entries never use a Clockify task.
- If no tag clearly fits an entry, write `?` and flag it in the summary note.

---

## Step 4 — Write the descriptions

### Description style (CRITICAL — match the examples exactly)

The tone is **professional and direct**. Descriptions are **noun phrases** that state the action and the subject. No articles at the start in Spanish. No filler words. Specific enough to be meaningful, not so technical that a non-developer can't understand.

**Spanish patterns (follow these exactly):**

| Action type | Spanish pattern | Example |
|-------------|----------------|---------|
| Creating new code | `Implementación de [what] en [where]` | `Implementación de job de alertas en módulo de pagos` |
| Updating/modifying | `Actualización de [what] en [where]` | `Actualización de configuración de variables de entorno` |
| Analysis/research | `Análisis de [what] para [purpose]` | `Análisis de opciones de cliente de mensajería para librería de integración` |
| Review/verification | `Revisión de [what]` | `Revisión de endpoints y configuración del workflow` |
| Fix/correction | `Correcciones en [what] por/para [reason]` | `Correcciones en scripts de transferencia de archivos por comentarios de code review` |
| Testing | `Pruebas de [what]` | `Pruebas unitarias de respuestas de error de la API` |
| Documentation | `Documentación de [what]` | `Documentación de comparativa de licencias para el equipo` |
| Writing | `Redacción de [what]` | `Redacción de correo con cambios listos para pase a QA` |
| Configuration | `Configuración de [what] en [where]` | `Configuración de variables de entorno en AWS` |
| Combined actions | `[Acción] y [acción] de [what]` | `Análisis y redacción de respuesta con estado de vulnerabilidades de la API` |
| Meetings | `Reunión: [topic]` | `Reunión: Planning del equipo` |
| Queries/support | `Revisión de [what] para [purpose]` | `Revisión de archivos de liquidación duplicados en producción para responder consulta del equipo` |

When an entry covers both investigating and writing the result (an email reply, a story, a plan), use the combined form `Análisis y redacción de ...`, not `Redacción de ...` alone.

**English patterns (parallel structure):**

| Action type | English pattern | Example |
|-------------|----------------|---------|
| Creating new code | `Implementation of [what] in [where]` | `Implementation of alerts job in payments module` |
| Updating/modifying | `Update of [what] in [where]` | `Update of environment variable configuration` |
| Analysis/research | `Analysis of [what] for [purpose]` | `Analysis of messaging client options for integration library` |
| Review/verification | `Review of [what]` | `Review of endpoints and workflow configuration` |
| Fix/correction | `Corrections to [what] for [reason]` | `Corrections to file transfer scripts from code review comments` |
| Testing | `Testing of [what]` | `Unit testing of API error responses` |
| Documentation | `Documentation of [what]` | `Documentation of license comparison for the team` |
| Writing | `Writing of [what]` | `Writing of email with changes ready for QA` |
| Configuration | `Configuration of [what] in [where]` | `Configuration of environment variables in AWS` |
| Combined actions | `[Action] and [action] of [what]` | `Analysis and writing of reply on API vulnerability status` |
| Meetings | `Meeting: [topic]` | `Meeting: Team planning` |
| Queries/support | `Review of [what] for [purpose]` | `Review of duplicated settlement files in production to answer team query` |

**Do NOT:**
- Use vague descriptions like "Working on feature X" or "Code changes"
- Start with "I" or use first person
- Add punctuation at the end of the description
- Use deep technical jargon (class names, method signatures, stack traces)
- Use markdown, asterisks, or formatting inside the description
- Copy prompts literally or mention conversations, sessions, or tools
- Mention AI, assistants, skills or agents in client project entries (memory may allow it for internal projects)
- Put ticket ids or people's names in the description (the ticket goes in the tag)
- Translate product, service or module names, or replace the name the team uses with one read from code (a config key, a client class): name the system as the team calls it
- Name a helper library or client repo as if it were its own product: name the service it belongs to
- Use words that read as a mistake for planned work (`desvío`, `arreglo`): write `cambios`
- Call the people who answered `cliente` unless memory says so: write `equipo`
- Add time hints such as `próximo` or `futuro`: the entry describes the work done
- Leave a review vague (`Revisión de implementación de X`): say what was reviewed or decided (`Revisión de avance de X y definición de pruebas con cola local`)

**DO:**
- Start with a capital letter and keep it to one line (about 18 words or fewer)
- Name the module, service, or component, with the unified spelling from memory
- Name the environment when testing (QA, HML, DEV, local, producción)
- Be specific about what changed or was verified
- Use the fixed descriptions for recurring work: `Actualización y seguimiento de tareas`, `Redacción y envío de reporte semanal`

---

## Step 5 — Output the proposal

One block per day, in chronological order, with the day's total and target in the heading. Entries already in Clockify are not repeated; mention them as `N h ya cargadas` in the heading. Tags go as short aliases defined once under the last block.

````
**Martes 03/03 — 8.00h**
```
08:30-09:30 [SP]        Implementación de reintentos en servicio de notificaciones
09:30-10:30 [SP]        Pruebas en ambiente QA de reintentos del servicio de notificaciones
10:30-10:45 [Reuniones] Reunión: Daily del equipo
10:45-13:00 [Proyecto]  Análisis de opciones de cliente de mensajería para librería de integración
14:00-16:00 [Proyecto]  Implementación de validaciones de configuración en librería de integración
16:00-17:15 [SP]        Redacción de correo con cambios listos para pase a QA
```

Tags:
- **SP:** `<SUPPORT_TAG>`
- **Reuniones:** `<MEETINGS_TAG>`
- **Proyecto:** `<WORKSTREAM_TAG>`
````

Format rules:
- One line per entry: `HH:MM-HH:MM [alias] description`, aligned with spaces, inside a fenced block so the user can copy it.
- The heading shows the weekday, date and the day total including what Clockify already had; a partial day says `X.XXh hasta ahora`.
- Keep accents in the descriptions (UTF-8) when writing in Spanish.
- Only when the user asks for it, add a CSV per day: `"Proyecto","Tag","Descripción","Inicio","Fin","Hora (decimal)"`, all values quoted.

---

## Step 6 — Summary note

After the last block, add a short note stating:
- Per day: total, target, and hours already in Clockify
- Sources and period used
- Entries whose time slot was chosen without evidence or moved into the working window, with the original time
- Sessions skipped and why (personal environment, excluded work, already covered)
- Days short of their target, with the missing hours and a direct question about what else was done
- Entries with tag `?`
- Day totals computed with a script (the loader's dry run), never added by hand

End by asking which days the user approves as they are and what to change. Hours are an estimate from activity; the user adjusts before logging them. Do not mention AI or tools in the note.

---

## Step 7 — Load the approved days

Only when the user approves days explicitly ("cargalo", "dale"). Each new approval covers only the days it names. A subagent never runs this step: it hands the proposal back to the main session.

1. Write the approved entries to a file in the scratchpad, one tab-separated line each (tag names can contain `|`): `YYYY-MM-DD<TAB>HH:MM<TAB>HH:MM<TAB><project name><TAB><tag name or empty><TAB><description>`. Use the exact names from Clockify.
2. Dry run, and compare the totals per day with the proposal shown:
   ```bash
   python3 ~/.claude/skills/timesheet/scripts/clockify_load.py <file>
   ```
   It checks the quarter-hour blocks, the 3h cap, overlaps, the trailing period, that every project and tag exists, and aborts if any of those days already has entries in Clockify. If a total differs from what the user approved, say so before loading.
3. Load with `--apply`. Billable comes from the project. If it stops midway it lists what was loaded and what was not sent: read the day back, show the user what is missing and never reload the whole file.
4. Read the days back with `clockify.py --from --to` and report the total per day.

Fixing an entry already loaded (moving it, renaming it) is a `PUT` per entry with the same fields; do it only on the user's request and read the day back after.
