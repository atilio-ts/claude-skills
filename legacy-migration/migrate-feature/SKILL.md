---
name: migrate-feature
version: 1.0.0
description: |
  Migrates one or more endpoints of a feature from a legacy API to its modern
  Clean Architecture project (domain → application → infrastructure → api), starting from the
  legacy sheet written by /legacy-analyze. Builds a plan with legacy → modern equivalences,
  deviations and blockers, waits for confirmation, implements with tests for each layer and
  updates the docs. Use to port a feature, one endpoint or one commit at a time.
trigger: /migrate-feature
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
  - Skill
---

# /migrate-feature

Ports a legacy feature with functional parity: same endpoints, headers, domain rules and
errors, reorganized into the layers and conventions of the project. Everything specific to the
project (paths, precedents, domain rules, test style) is read from its migration guide, never
assumed.

Language: skill instructions are in English; everything written for people (plan, notes,
docs, test names, messages) is in Spanish with accents, unless the project guide says otherwise.

## Usage

```
/migrate-feature widgets "POST /v1/widgets"
/migrate-feature widgets                       # every pending endpoint of the feature
/migrate-feature widgets --plan .vscode/temporary/01-widgets
/migrate-feature widgets --apply .vscode/temporary/01-widgets/plan.md --commit 2
/migrate-feature widgets --apply .vscode/temporary/01-widgets/plan-1-cliente-rest.md
/migrate-feature widgets --fix .vscode/temporary/01-widgets/review.md --commit 2
```

`--commit <n>` limits `--apply` and `--fix` to commit `n` of "Commits propuestos": only its
endpoints, with their tests, docs, Postman and notes. Without `--commit`, the whole plan. A
sub-plan `plan-<n>-<tema>.md` is already the scope of a single commit.

## Modes

| Mode | Used by | Does | Does not |
|---|---|---|---|
| Interactive (no flag) | Manual use | Steps 1 to 7, waiting for confirmation in Step 4 | — |
| `--plan <folder>` | `/modernize-feature`, stage 2a | Steps 1 to 4 and writes `<folder>/plan.md` | Ask questions, write code |
| `--apply <plan.md>` | `/modernize-feature`, stage 2c | Steps 5 to 7 on the already approved plan | Ask questions, port primitives, change the plan |
| `--fix <review.md>` | `/modernize-feature`, stage 4b | Fixes only the findings marked `corregir` | Touch anything outside the finding |

With a flag there is nobody to ask: where interactive mode asks, these modes write the blocker
in the corresponding file and finish.

---

## Step 1 — Load the context

The project docs live under `.vscode/`: `.vscode/CLAUDE.md` and the migration guide
`.vscode/docs/migration-guide.md`. If the guide does not exist, suggest filling it from
`templates/migration-guide.md` of this flow, then stop.

Read in full, in this order:

1. The project `CLAUDE.md`: component map, conventions, gotchas. From its docs index, the API
   doc (headers, token, errors, global deviations), the testing doc and the doc of the most
   similar feature already migrated (known problems and approved deviations).
2. The migration guide. Required sections: `## Fuentes` (with `Backend:`), `## Features`,
   `## Precedentes`, `## Reglas del dominio`, `## Decisiones que no se reportan`, `## Entrega`,
   `## Revisión de seguridad`. If one is missing, stop and name it. Also read `## Imports`,
   `## Reglas de ArchUnit`, `## Forma del código`, `## Diferencias de framework`,
   `## Tests esperados`, `## Checklist de cierre` and `## Estado por feature`.
3. If `## Fuentes` says `Backend: mq-as400`, read `reference/mq-as400.md` of this skill and the
   project docs it points to (ported primitive layouts, command selection, warnings).
   Any other value: ask the user to confirm the parity criterion before going on.
4. The legacy sheet `.vscode/docs/legacy/<feature>.md` (path from the guide).

On a contradiction, the code wins: for behavior, the legacy over the sheet; for layer
distribution, the modern code over the docs. In interactive mode and with `--plan`, note the
difference in the plan; with `--apply`, write it in `implementation-notes.md` and stop.

If the sheet does not exist, run `/legacy-analyze <feature>` and continue with its result. If
the sheet has `[PENDIENTE]` items affecting the requested endpoints, show them and ask how to
proceed before planning. With `--plan`, if the sheet is missing or has such items, write
`plan.md` with only the "Bloqueantes" section and finish.

If the requested endpoint already shows as migrated in the guide, say so and stop.

## Step 2 — Look for precedents

Before deciding the shape of anything, look at how the project already did it and copy that
shape. The table is `## Precedentes` of the guide: for each type of piece (read endpoint,
write endpoint, backend command, non-backend client) it names the class to copy.

Before creating a class (model, DTO, utility, exception), check whether it already exists in
the shared libraries listed in `## Fuentes`. The modern layers may depend on them as the guide
allows. Duplicating a shared class forces rework later.

Only if the guide has no precedent for the piece, look at how it was solved in the code, not
just the docs, of the sibling projects and the template listed in `## Fuentes`. If the
conventions of the project (`CLAUDE.md`, guide) differ from a precedent, the project wins. If
the guide has no `## Precedentes` rows yet (first feature), the shape comes from the guide's
`## Forma del código` and the existing code of the layers.

## Step 3 — Inventory the pieces

With the sheet, list every piece the endpoint needs and its status in the modules:

- Backend commands: the ones that are missing go in the plan under "Primitivas faltantes"
  (see `reference/mq-as400.md`). `--apply` does not port them.
- Non-backend clients (REST, SOAP) that do not exist: they go under "Clientes faltantes
  (no MQ)", with the legacy source, the config (where the project reads it), the build
  dependencies and the precedent they follow. Each is its own commit with its sub-plan
  `plan-<n>-<tema>.md`; if another feature needs it too, propose a prior branch without
  endpoints (see `/modernize-feature`).
- Dependencies without source (a library with no jar and no code in the legacy paths or the
  sibling repos of `## Fuentes`): blockers. List them in the plan and ask.
- Contract methods, DTOs, models, enums, exceptions, mappers: exists, partially exists, or
  missing.
- Domain rules of `## Reglas del dominio` that the endpoint touches: each one is an
  equivalence in the plan.

## Step 4 — Present the plan and wait for confirmation

Show, without writing files (the plan is Spanish; this is the shape):

```
Feature: widgets — POST /v1/widgets

Equivalencias
  WidgetControllerImpl.createWidget          → WidgetController.createWidget
  WidgetsServiceStrategy                     → CreateWidgetImpl: <regla del dominio y su cita>
  <comando legacy>                           → ya portado / primitiva faltante

Archivos
  domain          (sin cambios: CreateWidgetRequestDTO ya existe)
  application     + feature/widget/ICreateWidget.java
                  + feature/widget/impl/CreateWidgetImpl.java
  infrastructure  (sin cambios)
  api             ~ controller/v1/WidgetController.java   (nuevo método POST)
  tests           + CreateWidgetImplTest, ~ WidgetControllerTest

Decisiones / desvíos respecto del legacy
  - <qué cambia> — legacy: <comportamiento> (`archivo:línea`); moderno: <comportamiento>; efecto para el cliente

Primitivas faltantes
  - <Comando> → sustantivo <sustantivo>

Clientes faltantes (no MQ)
  - <cliente> — fuente legacy, config, dependencias de build, precedente, commit y sub-plan

Postman
  ~ <colección>   (carpeta <endpoint>: request, 200 y errores; variables nuevas)

Commits propuestos
  1. <endpoint> — <archivos>

Bloqueantes / preguntas
  - <pregunta> — qué hace el legacy, qué haría cada opción (qué responde la API, qué cambia
    para el cliente, costo) y recomendación
```

The example shows the shape; the content comes from Step 3. A deviation or a question without
`file:line` evidence from the legacy does not enter the plan: it is not deduced from the
framework. A guard against the typical mistake: a filter, header default or behavior created
because the legacy framework "did it by default", when the legacy code does not use it.

Tests: if the guide has no `## Tests esperados`, or the project has few tests, the plan asks
which style to follow and how many tests per endpoint before anything is written. The answer
goes in the plan. `/tdd` sets only the rhythm (each test is seen failing before the code),
not the volume or the style.

If the guide's tests table asks for a test that pins no behavior (a setter, an unreachable
branch, a case another test already covers), do not write it blindly: say so in the plan under
"Bloqueantes / preguntas" and propose changing the guide.

**Do not write anything until the user confirms.** If they ask for changes, redo the plan and
wait again.

With `--plan`, the same content goes to `<folder>/plan.md` (create the folder if needed) and
the skill finishes there. Proposed commits are one per endpoint; more than one only if the
endpoint is large. Each commit lists its endpoints and files, and each missing primitive goes
in the first commit that uses it.

## Step 5 — Implement

With `--apply`, read the indicated `plan.md` and load the Step 1 context without planning
again. The plan is the scope: if the code or the sheet contradicts something in the plan,
stop and write the difference in `implementation-notes.md` instead of improvising. Write each
test before the code it covers (`/tdd` discipline).

In this order, compiling the module after each layer (build command from the project
`CLAUDE.md`):

1. **domain**: DTOs, models and enums where `## Reglas de ArchUnit` puts them. Only the
   dependencies the guide allows for this layer.
2. **application**:
   - New methods in the `I<Sustantivo>Contract` contract.
   - Exceptions in the package the guide names, extending `RuntimeException` or the base of the
     shared library that the legacy uses.
   - Use case `I<Verbo><Sustantivo>` with a single `invoke(...)`, and
     `impl/<Verbo><Sustantivo>Impl` with the contract by constructor. All the business logic of
     the legacy `*ServiceImpl` and strategy goes here: validations, the domain rules of
     `## Reglas del dominio`, ids derived by formula and output transformation. If a utility
     for that formula already exists, use it instead of creating another. An operation on a
     derived id looks the element up first and throws the "does not exist" exception (404) if
     it is not there; a use case may reuse another through its interface. If the legacy
     service wraps the backend calls in another exception, the use case does the same.
   - Static mapper `mapper/<Sustantivo>Mapper`.
   - No framework annotations beyond what `## Forma del código` and the project DI allow.
3. **infrastructure**: missing backend commands (their own plan, already approved in Step 4;
   with `--apply` stage 2b already ported them) and `<Sustantivo>ContractImpl` methods, one per
   backend call. If the legacy chooses between commands from an input value, the
   `ContractImpl` receives that value as a parameter and chooses the command; no business
   logic. See `reference/mq-as400.md` for the MQ specifics.
4. **api**:
   - Controller method with the same headers (`required` included) as the legacy, using the
     header-name constants of the project if the guide names them. It calls the use case and
     returns the response envelope of the guide's `## Forma del código`. No logic and no
     null check of headers the legacy does not check. Usual shape: `@Validated` on the class,
     `@Valid @RequestBody` on methods with a body, `@PathVariable("<legacy name>")`, input DTO
     to model with a static mapper method, and a delete without a response returns
     `ResponseEntity<Void>` with 200. Follow the precedent for any token or user parameter.
   - `@ExceptionHandler` in the project exception handler with the same status and code as the
     legacy.
   - The exception message travels in the exception itself. Backend error-code messages: see
     `reference/mq-as400.md`.
   - The cases of `## Diferencias de framework` of the guide (typed headers carry the same
     type as the legacy).

Do not reproduce the known problems listed in the feature doc of the project.

## Step 6 — Tests

The ones in `## Tests esperados` of the guide that apply. Each behavior is tested in a single
place, the cheapest test that pins it; do not repeat in one layer what another already pins.
No tests of setters or unreachable branches. Short names: condition + result. Nothing that
depends on today's date or the JVM time zone: fix them in the test. Global cases (trailing
slash, non-JSON `Content-Type`, unknown route) live in the one integration class the guide
names; add them in another only if the feature mapping changes the result. Never add cases to
another module's class. If `## Tests esperados` is missing, use the style and volume the user
chose in Step 4.

Typical set, adjusted to the guide:

- Use case test with the contract as an anonymous class.
- Mapper test, only for rules (not setters that copy a value).
- `ContractImpl` test; for MQ see `reference/mq-as400.md`. No separate flow test: the
  integration class covers the full flow.
- Controller test with standalone MockMvc and the project exception handler, one case per
  missing required header.
- The feature's own integration class, one case per endpoint, the response JSON, the feature
  errors and the backend error.

Run the project tests (command from `CLAUDE.md`). If they fail for environment reasons
(no access to the internal artifact repository, missing config the project needs to start),
report an environment problem; do not disable the test or hide the failure.

## Step 7 — Documentation

Update, using the docs index of the project `CLAUDE.md` for each path:

- The guide: the feature row in `## Estado por feature`.
- The feature doc: flow, rules, approved deviations, known problems and integration tests
  (create it with the shape of the existing ones).
- The API doc: endpoint row, headers and new handlers. The testing doc: new test classes.
  The integrations and setup docs: non-backend clients and new config.
- The project `CLAUDE.md`: the feature row in the component map and in the docs index; no
  detail.
- The legacy sheet: section "Estado en <proyecto>", with the branch and the SHA.
- The Postman collection and environments from `## Entrega`: one folder per endpoint with the
  request and the 200 and error responses, and new variables with `"enabled": true` in every
  listed environment. Each example comes from its request (`originalRequest` equal to the
  case). Postman is updated; it is never a reference for behavior.
- Backend-specific docs: see `reference/mq-as400.md`.

Every `file:line` citation written is verified by opening that line.

With `--apply`, also:

- Consolidate the layouts that stage 2b left in `<folder>/primitivas/*.md` into the project
  docs (see `reference/mq-as400.md`).
- Write `<folder>/implementation-notes.md` (with `--commit`, add a `## Commit <n>` section
  without rewriting the previous ones): files created and modified per module, primitives with
  their layouts, deviations from the legacy, and comments of more than one line that would be
  needed (they are not written in the code without approval).

Re-read edited files with accents to check there is no `U+FFFD`.

## Step 8 — Fixes (`--fix`)

Read `review.md` and take only the findings marked `corregir` (with `--commit`, only those of
the `## Commit <n>` section). For each: apply the minimal change at the cited `file:line`, add
or adjust the test that covers it, and change the mark to `corregido`, with the files touched.
If a finding cannot be fixed without leaving the approved plan, or its cause is in a shared
library (`## Fuentes`), write it as `requiere decisión` (with the option of fixing the
library: the root fix is to publish a new version) and go on with the next one.

---

## Never invent

- Every business rule, validation, header and error code comes from the sheet or the cited
  legacy code. If it is missing, ask; do not complete it by analogy or deduce it from the
  framework.
- An intentional deviation from the legacy is made only if it is in the approved plan or in
  `## Decisiones que no se reportan`.
- If the cause of a problem is in a shared library, say so before patching the project.
- Do not change the build settings or the versions of the shared libraries without explicit
  confirmation.
- Derived artifacts such as the Postman collection are updated, never used to decide behavior.

## Style

- Code like the module's existing code: no explanatory comments, no step comments, no
  references to other projects. No comment longer than one line without prior approval.
- Nothing to silence the IDE: no `serialVersionUID`, `@SuppressWarnings`, auto-generated
  `TODO`, empty Javadoc or unused imports.
- Spanish with accents in tests, messages and docs (UTF-8, never strip `ñ á é í ó ú`).
- No mention of tools or of how the code was produced.
- Step by step: do not take actions that were not asked for.
- Do not commit. At the end, suggest `/commit-message`.

## Final output

- Files created and modified, grouped by module.
- Result of the project tests, with environment failures separated from real ones.
- Deviations from the legacy, if any.
- Next step: `/migration-review <feature>`.

With `--plan`, `--apply` or `--fix`: the path of the written file and, in one line, whether any
blocker or `requiere decisión` remains.
