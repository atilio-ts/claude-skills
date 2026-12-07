# migrate-feature — MQ / AS400 backend

Loaded only when `## Fuentes` of the migration guide says `Backend: mq-as400`. The core is
reached over IBM MQ with fixed-width primitives (`<CommandBase>` of the MQ connector
library); parity means the same bytes to MQ.

## Step 3 — Missing primitives

- Commands that do not exist in `infrastructure` are ported with the `/migrate-primitive` flow
  and enter the plan. With `--plan` they go in "Primitivas faltantes", each with its noun
  (`<sustantivo>`), so stage 2b ports them; `--apply` does not port them.
- Each missing primitive goes in the first commit that uses it.
- Read the project's primitive docs (layouts already ported, command selection, warnings about
  derived ids and bank codes) before listing what is missing.

## Step 5 — infrastructure

- `<Sustantivo>ContractImpl` has one method per core call. It only chooses and runs the
  command; no business logic. If the legacy chooses the command from an input value, the
  `ContractImpl` receives it as a parameter.
- With `--apply`, the commands are already ported by stage 2b, with the layout identical byte
  by byte to the legacy (`makeRequest` / `processResponse`).

## Step 5 — error messages

- There is no own message bundle: `error.mq.<code>` comes from the message bundle of the
  app-directory, outside the project repo. If the core returns a code with no key, write it in
  the plan and ask; a new key goes in the app-directory repo.

## Step 6 — Tests

- `ContractImpl` test with `<fake executor>.respondTo(...)`: the response is
  built field by field with the legacy lengths. If the project has no such fake yet, the plan
  includes it.
- Integration classes read the MQ config and the messages from the app-directory that the
  project points to (path in its `CLAUDE.md`). Without the app-directory, the app does not
  start and those tests fail: report it as an environment problem, not a code failure.
- Environment failures also include no access to the internal artifact repository.

## Step 7 — Documentation

- Consolidate in the project's primitive doc the layouts that stage 2b left in
  `<folder>/primitivas/*.md`; new primitives go in that doc.
- Each Postman example uses an `error.mq.<code>` that the command of that endpoint returns.
- The version of the shared libraries named in the docs is the one in the build file.

## Step 8 — Fixes

- A finding whose cause is in the shared libraries (for example, messages of the library's
  general exception handler) is `requiere decisión`: the root fix is to publish a new version.
