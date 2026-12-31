---
name: modernize-feature
version: 1.0.0
description: |
  Orchestrates the full migration of a feature from a legacy API to its modern Clean
  Architecture project, from the legacy sheet to the push: branch, plan, primitives,
  implementation, tests, Postman, review (parity, security, optional CodeRabbit), commits,
  contracts, final review and push. Delegates each stage to a sub agent and keeps every
  approval in the main session. Leaves the state in .vscode/temporary/<NN>-<feature>/estado.md
  so the work can resume in another session. Use to migrate any feature listed in the
  project's migration guide.
trigger: /modernize-feature
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
  - Agent
  - Skill
  - AskUserQuestion
---

# /modernize-feature

Drives the cycle of one feature. Sub agents run the stages, each with a single responsibility;
this skill decides the order, builds their inputs, consolidates their outputs and asks for every
approval. Everything specific to the project (paths, features, deliverables, security criteria)
is read from its migration guide, never assumed.

Language: skill instructions are in English; everything written for people (state file, plan,
review, comments, user story, messages to the user) is in Spanish with accents, unless the
project guide says otherwise.

## Usage

```
/modernize-feature widgets "POST /v1/widgets"
/modernize-feature widgets                      # every pending endpoint of the feature
/modernize-feature widgets --desde 4            # resume from a stage
```

`--desde <stage>` takes a stage name as listed in `estado.md` (`0`, `1`, `2a`, `2b`, `2c`, `3`,
`4`, `4b`, `5-6`, `7`, `8`, `9`). Inside the per-commit cycle it applies to the first commit
without a SHA in `estado.md`.

---

## Rules

- **Agents first.** Before any stage, check that `phase-validator.md` exists in `.claude/agents/`
  or `~/.claude/agents/`. If it does not, stop: tell the user to run `/custom-init --migration`
  in the project and restart the session. Never run a stage without its agent.
- **Approvals belong to the main session.** Sub agents cannot ask: each one leaves its result in
  a file and finishes. Gates G1 to G5 are asked here, one at a time, and never taken as approved
  because of an earlier answer.
- **Step by step.** When a stage ends, update `estado.md`, report in a few lines and wait for the
  user's order for the next one. Never chain the next stage (agents, rebase, docs, commits) even
  if it is the logical one.
- **Every question is explained.** A gate or decision states what the legacy does (with
  `file:line`), what each option would do (what the API answers, what changes for the client,
  cost) and which one is recommended. Never just "A or B?" and never a finding code without
  context.
- **Every commit and every push needs its own approval.**
- **Commit messages** come from `/commit-message`, one per commit, for the API and for the
  contracts repo.
- **Up-to-date SHA.** After a rebase, an amend or a fixup of commits already recorded, update in
  the same step the SHA in `estado.md` and in `merge-changes-order.md` (keeping the old one in
  parentheses). Rewriting an already pushed branch needs approval and is pushed with
  `--force-with-lease`.
- If the cause of a problem is in a shared library named in `## Fuentes`, say so before proposing
  a patch in the project: the root fix is a new version of the library.
- If the tests fail twice in a row in the same stage, stop and show the failure to the user.
- Only this skill runs the full test suite (command from the project `.vscode/CLAUDE.md`).
- **Phase validation.** When stage 0, 2a, 2b, 2c or 4b ends, and before G3, launch
  `phase-validator` with the stage, the folder, the base, `n` and the report of the agent that
  ran the stage. On `ROJO`, relaunch that agent with `<folder>/validacion/<stage>.md`; a second
  `ROJO` in a row, stop and show it to the user. The gate is asked only on `VERDE`.
- After every stage, update `estado.md` before moving on.
- Never `git stash`, `reset` or `checkout` files with changes unrelated to the feature without
  asking.
- `/comment-story` writes only to `<folder>/comentarios.md`; nothing is published to Jira or
  anywhere else.
- Requirements on the machine: `git`, `rg`. `coderabbit` is optional.

## Step 1 — Load the project and the state

1. Read the project `.vscode/CLAUDE.md`, the migration guide `.vscode/docs/migration-guide.md`
   and, in `.vscode/temporary/0-guides/`, `merge-changes-order.md` and `pendientes.md` (create them
   from `templates/` if missing). If the guide does not exist, suggest completing it from
   `templates/migration-guide.md` of this flow, and stop. `.vscode/temporary/` holds the work
   notes; none of this is committed.
2. Read the guide sections this skill uses: `## Fuentes` (including `Backend:`), `## Features`,
   `## Entrega` and `## Revisión de seguridad`; the delivery checker and the agents read the
   rest. If a required section is missing, stop and name it.
3. Check the requested feature is in `## Features`. Contracts repo, Postman environments, base
   branch rule and where the MR is opened come from `## Entrega`.
4. Look for `.vscode/temporary/*-<feature>/`. If it exists, read its `estado.md` and resume from
   the first stage not completed (or from `--desde`). If not, create
   `.vscode/temporary/<NN>-<feature>/` with `NN` = next free two-digit number, and write
   `estado.md` from `templates/estado.md`, filling endpoints, branch, base and contracts repo.
   `<folder>` below is that folder.

`estado.md` keeps one row per stage and, in the per-commit cycle, one row per stage of each
commit of the plan (`Commit <n>: <tema> — <stage>`). Legend: ⬜ pending, 🔄 in progress, ✅ done,
⛔ blocked; `n/a` with the reason when a stage does not apply. Notes carry the file produced and
the SHA.

## Step 2 — Prepare the feature (stage 0)

1. If the legacy sheet `.vscode/docs/legacy/<feature>.md` (path from `## Features`) does not exist or
   has `[PENDIENTE]`, launch `legacy-analyst` with the feature and the endpoints. If its answer
   lists blockers for the requested endpoints, show them and ask whether to resolve them, take
   those endpoints out of scope or stop the cycle.
2. Always offer `/user-story` (ask; the user may decline). If accepted, run it with the feature,
   the endpoints and the sheet, and save the result as `<folder>/user-story.md`. Record in
   `estado.md` whether it was written or skipped.

### Dependencies that are not the main backend

If the sheet needs a client that does not exist yet and is not the project's main backend (REST,
SOAP, and so on):

- If only this feature uses it, it goes as one or more commits of its own inside the feature,
  each with its sub-plan `plan-<n>-<tema>.md`.
- If more than one feature needs it, propose a previous branch with no endpoints,
  `feature/<noun>`, with its folder `.vscode/temporary/<noun>-integration/`, its `plan.md` and a
  section "Ajustes a planes previos" saying which blockers of other plans it closes. It follows
  the same per-commit cycle and enters the Merge Queue before the feature. `## Precedentes` of
  the guide names the class to copy.
- If there is no source of the legacy client (a library with no jar or code), it is a blocker.

## Step 3 — Branch (stage 1)

1. `git status --short`. If there are changes that are not of this feature, show them and ask how
   to continue.
2. If `merge-changes-order.md` already has a row for `feature/<feature>`, use that branch.
   Otherwise the base is the last branch of the table that is not `merged`, or the base branch
   of `## Entrega` if there is none (`git fetch` first).
3. Propose name and base; with the user's confirmation, `git switch -c feature/<feature> <base>`.
4. Add the row to the Merge Queue and to the Change Log.

## Step 4 — Plan (stage 2a, G1)

Launch `feature-implementer` in mode `--plan <folder>` with the feature and the endpoints. Show
`plan.md` in full. **G1**: the user approves, asks for changes (relaunch with them) or stops.
Blockers of the plan ("Bloqueantes / preguntas") are resolved before approving. After G1,
write the "plan approved" comment (see Step 12).

## Step 5 — Primitives (stage 2b)

If `plan.md` lists "Primitivas faltantes", launch one `primitive-porter` per command, in
parallel, with the command, the noun and the folder. Wait for all. If one stopped, show the
reason from `<folder>/primitivas/<Command>.md` and ask. It runs once, before the per-commit
cycle; the plan assigns each primitive to the first commit that uses it. If the plan lists none,
mark the stage `n/a`.

## Step 6 — Per-commit cycle (stages 2c to 5-6)

The endpoints of a feature usually touch the same files (controller, handler, tests,
configuration), so they cannot be split into commits afterwards. For each commit `n` of
"Commits propuestos" in `plan.md`, in order, run stages 2c, 3, 4, 4b and 5-6 with the scope of
that commit. A commit that is only Postman runs 3 and 5-6. At the start of each round,
`git status --short` must show no uncommitted changes of the feature.

### Stage 2c — Implementation

Launch `feature-implementer` in mode `--apply <folder>/plan.md --commit <n>` (or
`--apply <folder>/plan-<n>-<tema>.md` if the commit has a sub-plan). If it reports a
contradiction with the plan, show it and go back to G1 with the adjusted plan.

### Stage 3 — Tests and Postman

1. Run the full test suite (command from the project `.vscode/CLAUDE.md`). Separate environment failures
   (no access to the internal artifact repository, missing local copy of the configuration
   directory the project documents) from real ones. With real failures, relaunch
   `feature-implementer` with the detail; a second failure in a row, stop.
2. Verify the Postman collection has a folder per endpoint of the commit, with the 200 and the
   error responses, and that every `{{variable}}` it uses is defined, with `"enabled": true`, in
   every environment listed under "Environments de Postman" of `## Entrega`:

```bash
rg -o -N '\{\{[^}]+\}\}' <collection>.json | sort -u
```

   Every example response must be able to come out of its request: `originalRequest` equal to the
   case, variables that produce that result (a "nonexistent bank" does not use an existing bank)
   and an error code that the endpoint's backend operation returns according to the sheet, not
   the one of another feature. No variables for headers the legacy does not use. Postman is
   updated; it is never a behavior reference.
3. Tell the user to re-import the collection and the environments in Postman (editing the `.json`
   does not update what was already imported).

### Stage 4 — Review (G2)

The uncommitted changes are the ones of commit `n`. In parallel:

| Reviewer | How | Output |
|---|---|---|
| `parity-reviewer` | Agent, always, with feature, base, commit `n` and output path | `<folder>/review/<n>-paridad.md` |
| `security-reviewer` | Agent, when the feature or commit meets a condition of `## Revisión de seguridad` of the guide; pass the path of the contracts repo from `estado.md` and, if that section names a model, that model | `<folder>/review/<n>-seguridad.md` |
| CodeRabbit | Optional: if the `coderabbit` CLI is installed, `coderabbit review --uncommitted --include-untracked --agent > <folder>/review/<n>-coderabbit.md` in the background; if not, suggest installing it and continue | `<folder>/review/<n>-coderabbit.md` |

Pass every reviewer the list of already approved decisions so it does not repeat them:
"Decisiones / desvíos" of the plan, `## Decisiones que no se reportan` of the guide, the accepted
deviations of the feature doc and the decisions of `pendientes.md`.

Consolidate in `<folder>/review.md`, section `## Commit <n>`: first the sources with their count
(CodeRabbit: `findings` and `reviewedFiles` of its output; if there is no `review_completed`, it
failed and is relaunched), then the numbered findings, each with origin, severity, `file:line`
and proposal. Merge duplicates. Ask the user for a manual review of the diff (`git diff` and new
files) so they can add their own findings. If the user brings an external audit
(`<folder>/auditoria-externa.md`), its findings go in the subsection `### Auditoría externa`,
with origin `externa`, and go through the same G2.

**G2**: for each finding the user chooses `corregir` or `descartar (motivo)`. Record it in
`review.md`.

### Stage 4b — Fixes

If there are findings marked `corregir`: launch `feature-implementer` in mode
`--fix <folder>/review.md --commit <n>`, go back to stage 3 and relaunch only the reviewers whose
findings were fixed, limited to those fixes: `parity-reviewer` with `--recheck <numbers>` and
output `<folder>/review/<n>-paridad-recheck.md`; CodeRabbit with output
`<folder>/review/<n>-coderabbit-g2.md`. Findings marked `requiere decisión` are shown to the
user.

### Stages 5-6 — Commit `n` (G3)

1. `git add` by name of the files of `git status --short` that this round touched. Never
   `git add -A` or `.`. If a file unrelated to the feature shows up, ask.
2. `/commit-message` for the message.
3. **G3**: show files and message; commit only with the approval of that commit.
4. Record the SHA in `estado.md` and in `merge-changes-order.md` (state `lista` when it is the
   last commit of the plan). Write the "commit" comment (Step 12).
5. If commits remain in the plan, go back to stage 2c with `n + 1`.

## Step 7 — Contracts (stage 7, G4)

- No contracts repo (`## Entrega` says `no hay`): mark the stage `n/a — pendiente (sin repo)` in
  `estado.md` and leave `pendiente (sin repo)` in the Contratos column of
  `merge-changes-order.md`.
- With a contracts repo: launch `contract-syncer` with the source backend (the API repository
  name, unless `## Entrega` says otherwise), the repo path, the branch (same name as the API
  one), the endpoints and the folder. Show `<folder>/contratos.md` and the contracts repo diff.
  **G4**: with approval, `/commit-message` in that repo and commit (its own approval for that
  commit).

## Step 8 — Final review (stage 8)

1. Launch `parity-reviewer` on the whole feature (`--base <base>`, no `--commit`), with output
   `<folder>/review/final-paridad.md`. The per-commit review does not see what is cross-cutting
   (filters, handlers, headers repeated in every endpoint, framework differences). Every
   remaining difference goes through G2; those not fixed are noted in the sheet as a pending
   decision or approved deviation. A fix that goes into an already made commit (amend or fixup)
   needs approval and updates the SHA (rule "Up-to-date SHA").
2. Launch `delivery-checker` with the folder, the branch, the base and the contracts repo. With
   `PENDIENTES`, resolve each one in the stage it belongs to and run it again.

## Step 9 — Push (stage 9, G5)

1. **G5**: ask approval for `git push -u origin feature/<feature>` of the API. If it applies, a
   separate approval for the contracts repo push.
2. Update `merge-changes-order.md` (state `pusheada`, SHA, Change Log) and `estado.md`. Write the
   "push" comment (Step 12).
3. Remind the user that the MR or PR (platform and target from `## Entrega`) is opened when the
   previous branch of the Merge Queue is already `merged`.

## Step 10 — Verification in the test environment

Not a gate and it does not block. When the user reports the result of verifying the feature in
the test environment, note it under "Verificaciones en homologación" in `estado.md` and write the
"verification" comment (Step 12).

## Step 11 — Resume

Every run starts at Step 1: with a folder that already has `estado.md`, go to the first stage
not completed. Check `git log` against the SHA of `estado.md` before resuming; if they differ,
ask what happened (rebase, amend) and update them.

## Step 12 — Milestone comments

At each milestone (plan approved, each commit, push, verification in the test environment) run
`/comment-story` with the facts of that milestone (feature, endpoints, commit and SHA, review
result, what was verified). Show the comment, append it to `<folder>/comentarios.md` under a
heading with the date and the milestone, and continue. It is part of the stage that ended; it is
not a gate and publishes nothing.

## Example

```
/modernize-feature widgets "POST /v1/widgets"
```

Step 1 finds no folder and creates `.vscode/temporary/03-widgets/` with `estado.md`. Stage 0 runs
`legacy-analyst`, offers `/user-story`, and waits. After the user orders it, stage 1 proposes
`feature/widgets` from the last unmerged branch of the Merge Queue and waits for confirmation.
Then 2a writes `plan.md` and stops at G1. Each later stage ends the same way: `estado.md`
updated, a few lines of report, and the wait.

## Never invent

- No gate is taken as approved without an explicit answer from the user at that moment.
- If an agent did not leave its output file, the stage is not complete: its result is not
  reconstructed.
- The branch base comes from `merge-changes-order.md` or from `## Entrega`; no other is chosen.
- Paths, feature lists, contracts repo, Postman environments and security criteria come from the
  guide; if one is missing, ask or stop, never fill it in.
- Legacy behavior is emulated only with `file:line` evidence in the legacy code; it is not
  deduced from the framework. Every deviation from the legacy is reported with its effect and
  its alternative and applied only if approved.
- One behavior, one test, in the cheapest test that pins it. If the guide demands a useless test,
  propose changing the guide.
- Nothing is created or left to silence the IDE (annotations, fields, generated `TODO`, empty
  Javadoc).
- Derived artifacts such as Postman collections are updated; they are not a reference for
  behavior.

## Final output

- Path of `estado.md` with the state of each stage.
- Branch, SHA of each commit and push state.
- Path of `comentarios.md` if comments were written.
- Pending: features without a contracts repo, test-environment verification, findings discarded
  with a reason.
