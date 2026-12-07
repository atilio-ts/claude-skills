---
name: migration-review
version: 1.0.0
description: |
  Reviews a feature migrated from a legacy API against its legacy sheet and the closing
  checklist of the project migration guide: endpoint parity, domain rules and errors,
  architecture rules, tests and docs (and primitive layouts when the backend is MQ/AS400).
  Only lists findings, never fixes. Use after /migrate-feature or before opening a migration PR.
trigger: /migration-review
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash
---

# /migration-review

Checks that what was migrated behaves like the legacy and follows the project conventions.
It produces a list of findings; it does not edit code. Everything specific to the project is
read from its migration guide, never assumed.

Language: skill instructions are in English; the findings file and its output name are in
Spanish with accents, unless the project guide says otherwise.

## Usage

```
/migration-review widgets
/migration-review                       # changes of the current branch against the base
/migration-review widgets --sin-tests   # does not run the project tests
/migration-review widgets --salida .vscode/temporary/01-widgets/review/2-paridad.md --commit 2
```

- `--base <branch>`: branch to compare against (default: the base branch of `## Entrega` of
  the guide; if it names none, `develop`).
- `--salida <file>`: besides showing them, writes the findings to that file, replacing its
  content. If the feature folder (the file's folder or its parent) has a `plan.md`, the scope
  is the endpoints and commands of the plan. It is the only file the skill writes.
- `--commit <n>`: with `--salida`, limits the scope to commit `n` of "Commits propuestos" of
  the plan, and the changes to review are the uncommitted ones (`git diff` plus
  `git status --short`).
- `--recheck <numbers>`: with `--salida` and `--commit`, checks only whether the indicated
  findings of the `## Commit <n>` section of `review.md` were fixed correctly and whether their
  fixes broke something nearby. It does not review the rest. Output `<n>-paridad-recheck.md`.

## What is not reported

- Decisions already approved: "Decisiones / desvíos" of the plan and every row of
  `## Decisiones que no se reportan` of the guide (plus the pending-decisions file and the
  accepted deviations the project docs list). They are reported only if the code does not do
  what was approved.
- Differences against derived artifacts such as the Postman collection: they are not a
  reference for behavior.
- Who edited a doc or when, if the docs folder is not under git: without history it is not
  inferred.
- Equivalent mutations (removing something that does not change the result, such as a
  redundant status annotation).

---

## Step 1 — Define the scope

The project docs live under `.vscode/`: `.vscode/CLAUDE.md` and the migration guide
`.vscode/docs/migration-guide.md`. Required
sections of the guide: `## Fuentes` (with `Backend:`), `## Features`, `## Precedentes`,
`## Reglas del dominio`, `## Decisiones que no se reportan`, `## Entrega`,
`## Revisión de seguridad`. If one is missing, stop and name it.

- With a feature: the endpoints and commands of its legacy sheet that the guide marks as
  migrated.
- Without arguments: `git diff --name-only <base>...HEAD` plus `git status --short`, and
  deduce the affected features from the packages touched.

Read the guide (`## Imports`, `## Reglas de ArchUnit`, `## Forma del código`,
`## Diferencias de framework`, `## Tests esperados`, `## Checklist de cierre`) and the sheet.
If `## Fuentes` says `Backend: mq-as400`, also read `reference/mq-as400.md` and run its extra
step. Without a sheet there is no base to measure parity: report it as a finding and review
only architecture, tests and docs.

## Step 2 — Endpoint parity

For each endpoint, compare the legacy controller with the modern one:

- Method and path.
- Headers: exact name and `required`, including how a missing optional header and a missing
  required one are answered (the cases are in `## Reglas del dominio` and
  `## Diferencias de framework`).
- Body and response: classes, fields and the envelope the guide defines (no extra wrappers
  the legacy did not have).
- HTTP status of success and of each error.
- Each case of `## Diferencias de framework` of the guide, checked against the endpoint.
  Global cases (trailing slash, non-JSON `Content-Type`, unknown route) are covered by the one
  integration class the guide names: ask for a test in the feature's own integration class
  only if its mapping changes the result. A test that repeats what another one pins is a
  finding, not coverage.

## Step 3 — Domain rules and errors

- Every rule of `## Reglas del dominio` that the feature touches matches the legacy, with the
  legacy `file:line` of the guide as the base.
- Every legacy validation in the sheet has its equivalent.
- Every legacy exception maps to the same status and code in the project exception handler,
  and its message comes from the exception or from the message source the guide names.
- If the legacy service wraps backend calls in another exception, the use case does the same,
  and a test forces the backend error and checks the status and the `code`.
- Operations on a derived id check that the element exists before calling the backend (404).

## Step 4 — Architecture

Search with `rg` (required) the patterns that `## Reglas de ArchUnit` and `## Imports` of the
guide forbid in each layer (framework annotations where DI is by registry, legacy-only
imports, libraries the modern layers must not use):

```bash
rg -n -e '<anotaciones prohibidas>' <application y infrastructure>/src/main
rg -n -e '<imports legacy sin equivalente>' <módulos>/src
```

- Each class in the package the architecture test demands (`## Reglas de ArchUnit`).
- Use cases `I<Verbo><Sustantivo>` with `invoke(...)`; contracts per noun.
- Layers as in `## Forma del código`: the controller only declares headers, calls the use
  case (it may map the input DTO to the model) and builds the response envelope; business
  logic is in application; the `ContractImpl` only chooses and runs the backend call.
- DTOs and models named and placed as the guide says.
- No duplicated utilities or utilities with no production calls: one formula, one utility.
- No known problems of the project feature docs replicated in the new code.
- No classes that already exist in the shared libraries of `## Fuentes`.
- No `serialVersionUID`, `@SuppressWarnings`, auto-generated `TODO` or empty Javadoc.

## Step 5 — Tests

- The tests of `## Tests esperados` exist for each new piece. If that section is missing,
  review against the style and volume the plan recorded.
- Finding **MEDIO**: a test that repeats what another one pins (including the global cases
  outside their one class), one that only tests setters or an unreachable branch, and one
  that depends on today's date or the JVM time zone.
- If the guide demands a test that pins nothing, report it and propose changing the guide.
- Unless `--sin-tests`, run the project tests (command from the project `CLAUDE.md`) and
  report the result. Separate environment failures (no access to the internal artifact
  repository, missing config the project needs) from real failures.

## Step 6 — Documentation

- Feature status updated in the guide's `## Estado por feature`.
- The feature doc with flow, rules and approved deviations; the endpoint in the API doc, the
  tests in the testing doc and the feature row in the component map of the project
  `CLAUDE.md`.
- "Estado en <proyecto>" section of the sheet up to date and without resolved `[PENDIENTE]`.
- Every `file:line` citation new or touched in docs and sheets: open the line and confirm it
  says what is cited.
- The version of the shared libraries named in the docs is the one in the build file.
- Postman: each example response comes from its request.
- No `U+FFFD` characters in touched files: `rg -l -e '\x{FFFD}' <files>`.
- Backend-specific docs: see `reference/mq-as400.md`.

---

## Never invent

- Every finding cites `file:line` of the modern code and, for parity, also of the legacy.
- If the legacy behavior cannot be determined (class without sources, missing config), report
  it as `[NO VERIFICABLE]` with the reason, not as a finding.
- Do not edit files (except the `--salida` one), even if the fix is obvious.
- Do not turn a framework default into a finding: a difference counts only with legacy
  evidence.

## Final output

Findings ordered by severity, one per line, in Spanish:

```
modules/api/.../WidgetController.java:28 — ALTO: header session_id es opcional; en el legacy es requerido (controllers/WidgetController.java:40).
modules/application/.../CreateWidgetImplTest.java — MEDIO: falta el caso de error del core.
.vscode/docs/migration-guide.md — BAJO: la feature sigue figurando como pendiente.
```

Severities: **CRÍTICO** (primitive layout, money, domain rule), **ALTO** (HTTP contract,
errors, architecture), **MEDIO** (tests), **BAJO** (docs, style).

Then the closing checklist of the guide with each item as ✅ / ❌ / `[NO VERIFICABLE]`, and the
project test result. If there are no findings, say so in one line.
