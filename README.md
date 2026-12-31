# claude-skills

Personal collection of skills for [Claude Code](https://claude.ai/code).

## Available skills

| Skill | Description |
|-------|-------------|
| [`/claude-docs`](./claude-docs/SKILL.md) | Creates or updates a project's documentation: a thin `.vscode/CLAUDE.md` index plus deep-dives in `.vscode/docs/`. Maps undocumented components, drafts project conventions from the code and confirms the rest with the user, audits existing docs against current code, migrates the old `.vscode/<module>-CLAUDE.md` layout, flags redundant/stale docs for confirmed deletion, and wraps Commands, Conventions and Gotchas in `<important if>` relevance blocks so Claude follows them. |
| [`/commit-message`](./commit-message/SKILL.md) | Generates a conventional commit message from the staged diff and project history. Proposes file grouping when nothing is staged and waits for approval before committing. |
| [`/custom-init`](./custom-init/SKILL.md) | Bootstraps a new project with the full productivity setup: verifies global MCPs, builds the knowledge graph, recommends stack-specific plugins/MCPs/skills, hands off to `/claude-docs`, links `.claude/` and `.omp/` to `.vscode/`, and hides every tooling path through `.git/info/exclude` (never `.gitignore`). Re-running it repairs repos set up by older versions. |
| [`/estimate`](./estimate/SKILL.md) | Produces a technical analysis and effort estimation document for a feature or change, including phases, impact map, and justified hours. |
| [`/new-skill`](./new-skill/SKILL.md) | Creates a new skill for this repo, or updates an existing one, following the conventions actually used across the current skill set (frontmatter, structure, README upkeep, local install) and enforcing agnostic content: no client or project names, values as placeholders resolved from memory, and a final sensitive-term sweep. |
| [`/postman-sync`](./postman-sync/SKILL.md) | Syncs Postman collections and environments with the code of their repos: maps collection to repo, adds missing endpoints and fixes stale ones, applies one naming convention to collections, environments and camelCase variables, fills every environment from old collections, properties and deploy configs, and verifies nothing is undefined. Current repo by default, `--all` for the whole workspace. |
| [`/readme`](./readme-generator/SKILL.md) | Generates or updates a professional README by analyzing the project's code, structure, and dependencies. Supports multiple output languages. |
| [`/reporte-proyecto`](./reporte-proyecto/SKILL.md) | Generates the weekly project status update for a client (Resumen, Avances Realizados, Problemas Encontrados, Próximos Pasos) from the week's tasks/comments and the previous report, in Spanish. Project key, site id and session prefix come from the user's memory, or are resolved through Atlassian and asked once. |
| [`/rewrite-commits`](./rewrite-commits/SKILL.md) | Rewrites the date and/or message of existing commits via git plumbing (no rebase -i or amend), regenerating messages with `/commit-message` and confirming before touching history. |
| [`/update-versions`](./update-versions/SKILL.md) | Updates the open project to the latest stable version of everything it pins (latest LTS for runtimes, exact versions, never `latest`): read-only inventory with official sources, compatibility proven in a throwaway copy, a phased plan executed by one subagent per phase under supervision, the version rule written into the project's docs, and a final report. |
| [`/comment-story`](./comment-story/SKILL.md) | Drafts follow-up comments for Jira tasks (environment deploys, test results, progress, code review, blockers, closures) as short plain-language paragraphs without code identifiers, in Spanish; can sweep all active tasks for unrecorded progress and publishes only on explicit approval. |
| [`/timesheet`](./timesheet/SKILL.md) | Proposes Clockify-format timesheet entries for a day, week, or range from the period's Claude Code and omp conversations, git changes across repos, commented tracker stories, and the entries already in Clockify. Entries are timed, capped at 3h, with project and tag, and completed to each weekday's target using the user's rules from memory, in Spanish or English. Loads the approved days through a validating loader with a dry run first. |
| [`/user-story`](./user-story/SKILL.md) | Drafts stories, bugs, analysis tasks, or meeting notes from loose requirements, for Jira by default (Asana only when named), matching the format of the project's recent stories. |
| [`/email`](./email/SKILL.md) | Writes work emails in Spanish with one uniform form across projects: incidents, status and requests, deploy or approval requests, replies, follow-ups. Fixed format and tone rules, a structure per type and a review checklist; project specifics come from `.vscode/docs/correos.md`. |
| [`/incident-report`](./incident-report/SKILL.md) | Structure for a production incident analysis: symptom, timeline, cause with cited evidence, quantified impact, measures and missing data. Used by the `incident-analyst` agent. |
| [`/handoff`](./handoff/SKILL.md) | Closes a session or passes the work to another one: checks what is done, pending and untested, then writes a self-contained prompt to paste in a new session. |
| [`/setup-backlog`](./setup-backlog/SKILL.md) | Parks a setup idea or annoyance in a backlog file in one line instead of fixing it mid-task, and lists or triages the backlog in a dedicated session. |
| [`/review-checklists`](./review-checklists/SKILL.md) | Router for stack-specific review checklists (Java/Spring/Quarkus, .NET, React, TypeScript/JavaScript) plus cross-cutting ones for payment pipelines and silent failures. Reads only the references that match the diff; used by the `reviewer` agent. |
| [`/change-impact`](./change-impact/SKILL.md) | Read-only impact analysis for risky changes to contracts, data, migrations or integrations: lists affected callers, consumers, data and rollback before the change, then compares with the real diff marking items `verificado`/`unverified`. Report in Spanish under `.vscode/temporary/impacto/`. |
| [`/adr`](./adr/SKILL.md) | Records architectural decisions as numbered ADRs in `.vscode/docs/adr/` (Spanish: contexto, decisión, alternativas, consecuencias), one per decision, with an index README. |

### Legacy migration kit

[`legacy-migration/`](./legacy-migration/README.md) is a staged, gated flow to port features from a legacy backend (AS400/COBOL over MQ, .NET, others) to a modern service: skills `/modernize-feature`, `/legacy-analyze`, `/migrate-feature`, `/migrate-primitive`, `/migration-review` and eight agents. Everything project-specific lives in each repo's `.vscode/docs/migration-guide.md` ([template](./legacy-migration/templates/migration-guide.md)).

## Agents

Subagents in [`agents/`](./agents/). Each has one job, a fixed model and hard limits, so the main session can delegate and run them in parallel.

| Agent | Model | Does | Never |
|-------|-------|------|-------|
| [`reviewer`](./agents/reviewer.md) | sonnet | Reviews the staged diff with `/review`, plus `/sec-audit` when it touches security-sensitive code; ranked findings and a verdict | Edits or commits |
| [`tester`](./agents/tester.md) | sonnet | Builds and runs the tests the project's own docs or test agents describe; reports failures with likely cause | Changes product code |
| [`implementer`](./agents/implementer.md) | sonnet | Implements an approved, scoped change test-first (`/tdd`) following the repo's architecture | Commits or widens scope |
| [`incident-analyst`](./agents/incident-analyst.md) | sonnet | Investigates logs and code, writes an `/incident-report` analysis | Touches code, config or environments |
| [`email-writer`](./agents/email-writer.md) | sonnet | Writes and polishes emails with `/email`, one file per email | Sends anything |
| [`scribe`](./agents/scribe.md) | sonnet | Drafts stories, tracker comments and team messages | Publishes or posts |
| [`system-expert`](./agents/system-expert.md) | sonnet | Answers about another system (legacy, sibling, consumer) from `.vscode/docs/systems/<name>.md` ([template](./templates/system-doc.md)) and its code, or from a code path given in the prompt | Edits anything |
| [`docs-keeper`](./agents/docs-keeper.md) | sonnet | Audits `.vscode/CLAUDE.md` and `.vscode/docs/` against the code with `/claude-docs`; reports mismatches in the public docs | Edits outside `.vscode/` |
| [`build-fixer`](./agents/build-fixer.md) | sonnet | Fixes build, compile, type and dependency errors (Gradle/Maven, tsc, Vite, webpack, Next, monorepos) with the smallest change, one error class at a time | Changes business logic, disables checks or tests |

`reviewer` preloads `/review-checklists` from this repo plus `/review` and `/sec-audit`, and `implementer` preloads `/tdd`; those three live in a separate repo, installed with `install.sh --src` (below). `build-fixer` and `implementer` are the only agents that edit code.

---

## What is a Claude Code skill

A skill is an instruction file that extends Claude Code with a custom command. When you invoke `/skill-name`, Claude loads the skill's instructions and executes them in the context of the current conversation.

Skills let you:
- Standardize repetitive tasks (commits, estimations, code reviews).
- Share workflows across projects and environments.
- Build a personal library of reusable commands.

---

## Skill structure

Each skill lives in its own folder inside `~/.claude/skills/` and contains a `SKILL.md` file:

```
~/.claude/skills/
└── skill-name/
    └── SKILL.md
```

For skills that cover several variants of the same task (e.g. different task types or output formats), `SKILL.md` can act as a thin orchestrator and delegate details to files in a `reference/` subfolder, read on demand instead of loaded every time:

```
~/.claude/skills/
└── skill-name/
    ├── SKILL.md
    └── reference/
        ├── variant-a.md
        └── variant-b.md
```

See [`user-story`](./user-story/SKILL.md) for a real example: it routes to a `reference/` file per task type (story, bug, meeting, analysis) and per platform (Asana, Jira).

`SKILL.md` has two parts:

**1. YAML frontmatter** — skill metadata:

```yaml
---
name: skill-name
version: 1.0.0
description: |
  One or two line description that Claude uses to decide
  when to activate the skill automatically.
allowed-tools:
  - Bash
  - Read
  - Glob
  - Grep
  - Write
  - Edit
---
```

**2. Markdown body** — the instructions Claude follows when running the skill. Can include numbered steps, examples, reference tables, and code blocks.

### Available tools

The `allowed-tools` field controls which tools the skill can use. The most common ones:

| Tool | What it does |
|------|--------------|
| `Bash` | Runs terminal commands |
| `Read` | Reads files from the project |
| `Write` | Creates new files |
| `Edit` | Modifies existing files |
| `Glob` | Finds files by pattern |
| `Grep` | Searches content inside files |

---

## Installation

`install.sh` symlinks every skill folder into `~/.claude/skills/` and every agent into `~/.claude/agents/`, so edits in the repo apply without reinstalling. It never overwrites a real file and only repoints an existing symlink with `--force`. The [`legacy-migration/`](./legacy-migration/README.md) agents are the exception: `/custom-init --migration` links them only in the projects that migrate.

```bash
./install.sh                         # everything in this repo
./install.sh --only reviewer,tester  # a subset, by skill or agent name
./install.sh --dry-run               # show what would change
./install.sh --dest ./other-repo/.claude                     # into a project instead of the user config
./install.sh --src ../other-skills-repo --only review,tdd   # link selected skills from another repo
```

Skills are available immediately; new agents appear after restarting Claude Code or in `/agents`.

### Verify the installation

In any Claude Code conversation, type `/find-skills` to list all installed skills, or just start typing `/` to see the autocomplete suggestions.

---

## Usage

Type the skill name prefixed with `/`:

```
/commit
/estimate
```

You can combine it with additional context in the same message:

```
/estimate
The feature adds Google OAuth authentication to the merchant portal.
Requirements are in @docs/auth-requirements.md
```

---

## Creating a new skill

### 1. Create the folder and file

```bash
mkdir -p ~/.claude/skills/my-skill
touch ~/.claude/skills/my-skill/SKILL.md
```

### 2. Write the SKILL.md

```markdown
---
name: my-skill
version: 1.0.0
description: |
  Clear description of what this skill does and when to use it.
allowed-tools:
  - Read
  - Bash
---

# My Skill Name

Instructions for Claude. Describe step by step what it should do
when this skill is invoked.

## Step 1 — ...

## Step 2 — ...

## Expected output

Describe what the skill should produce when it finishes.
```

### 3. Back it up to this repository

```bash
cp -r ~/.claude/skills/my-skill /path/to/this/repo/
```

### Best practices

- **Be specific in each step**: the more concrete the instructions, the more consistent the results.
- **Include examples**: showing the expected output format inside the skill avoids ambiguity.
- **One skill, one responsibility**: skills focused on a single task are more reliable than multipurpose ones.
- **Version your changes**: increment the `version` field in the frontmatter whenever the skill behavior changes.
- **Update this README**: add a row to the skills table every time a new skill is created.

---

## Updating an existing skill

Edit the `SKILL.md` directly in `~/.claude/skills/skill-name/` then sync the change back to the repo:

```bash
cp ~/.claude/skills/skill-name/SKILL.md /path/to/this/repo/skill-name/SKILL.md
```

The change takes effect in the next conversation that uses the skill.

---

## Uninstalling a skill

```bash
rm -rf ~/.claude/skills/skill-name
```

The skill stops being available immediately.

---

## Credits

Some checklists, the build-fixer agent and the change-impact and adr skills are adapted from [everything-claude-code](https://github.com/affaan-m/ECC), Copyright (c) 2026 Affaan Mustafa, MIT License.
