---
name: legacy-analyze
version: 1.0.0
description: |
  Surveys one feature of a legacy API and writes or updates its sheet at
  .vscode/docs/legacy/<feature>.md: endpoints, headers, request/response, flow from controller to
  the backend call, domain rules, errors, external dependencies and state in the modern
  project. Every fact is cited as file:line. Reads the project's migration guide for sources
  and features. Use before migrating a feature, or whenever the legacy behavior must be known.
trigger: /legacy-analyze
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash
  - Write
---

# /legacy-analyze

Produces the sheet of a legacy feature, which is the source of truth for migrating it and for
reviewing parity. It only reads the legacy code and never touches the modern code.

The sheet is written in Spanish (section titles included) unless the project's guide says
otherwise.

## Usage

```
/legacy-analyze <feature>
/legacy-analyze <feature> --update          # re-verify an existing sheet
/legacy-analyze "POST /v1/<resource>"       # by endpoint
```

---

## Step 1 — Load the migration guide

Read the project `.vscode/CLAUDE.md` and the migration guide `.vscode/docs/migration-guide.md`.
If the guide does not exist, suggest filling it from `templates/migration-guide.md` of this flow
and stop.

Read these sections of the guide: `## Fuentes`, `## Features`, `## Reglas del dominio`,
`## Imports`, `## Diferencias de framework`, `## Estado por feature`. If `## Fuentes` or
`## Features` is missing, stop and name the missing one.

`## Fuentes` carries a `Backend:` line.

- `Backend: mq-as400`: read `reference/mq-as400.md` (next to this file) before Step 4. It adds
  the tracing of commands and layouts, the configuration lookup and the `Primitivas` and
  `Configuración y mensajes` sections of the sheet.
- Any other value: ask the user which parity criterion applies to the backend calls before
  going on, and skip those sections.

## Step 2 — Resolve the feature

Take the feature from the argument and its entry points from the `## Features` table
(controller, services, sheet path). If the argument is an endpoint, find it with
`rg -n -e '@RequestMapping'` (or the legacy framework's equivalent) over the legacy API path
from `## Fuentes`. If it matches no row, ask.

If the entry points lead outside the paths listed in `## Fuentes`, say so and ask where the
sources are.

If `.vscode/docs/legacy/<feature>.md` exists (or `--update` is given), work in update mode: read the
whole sheet and re-verify every claim against the code instead of rewriting it from scratch.

## Step 3 — Trace the HTTP flow

For each endpoint of the feature, read the controller interface and its implementation:

- Method, path, path variables, query params.
- Headers with `required` true/false exactly as declared, and what the legacy answers when each
  is missing (status and code of the handler that catches it, in the project or in the shared
  libraries listed in `## Fuentes`). For an optional token header, follow what the factory
  does with null.
- Body and response classes, with their fields and `@Valid`/`@NotNull`-style annotations.
- The declared type of every header that is not `String` (`Date`, `Long`...) and what happens
  with a malformed value.
- What the implementation does before calling the service: how it obtains the token, which
  adapter it uses, what it validates, which exceptions it throws and with which status.
- Behavior that depends on the legacy framework version and changes in the modern one (for
  example how `code` is built from the status, a trailing slash in the path, a non-JSON
  `Content-Type` on a body). See `## Diferencias de framework`.

## Step 4 — Trace the logic and the backend calls

Follow each call down to the backend:

- Service and strategy: how it picks the implementation, which rules it applies and which
  exceptions it throws. Record which value reaches each step: if a strategy transforms a datum
  only to choose (for example normalizing a code) or if the transformed value goes on to the
  backend call and to any hash.
- The service's `try/catch` around backend calls: which exceptions it catches and which one it
  rethrows. It defines the error body the client sees when the backend fails.
- Domain rules: check each row of `## Reglas del dominio` that applies to the feature and find
  where the legacy implements it.
- Backend commands, configuration and messages: as described in the loaded reference.

Cite every datum as `file:line`. A layout, header, code or rule without a citation does not
enter the sheet.

## Step 5 — External dependencies

List the imports that are outside the legacy root package (`## Fuentes`):

```bash
rg -oN -e '^import [^;]+' <flow files> | rg -v -e '<legacy root package>' -e 'import java\.' | sort -u
```

Cross each one with `## Imports` of the guide. If one is not listed, look for it in the legacy
sources and libraries from `## Fuentes` and in the sibling repos the guide names
(`rg --files | rg -e '<Class>\.java'`), and record the result in the sheet.

## Step 6 — State in the modern project

For each command, DTO, exception and endpoint of the flow, look for it in the modern project
(by class name and by the backend identifier) and in the modern shared libraries from
`## Fuentes`, including pieces another feature already ported. Classify each as ported,
partial (exists but is not exposed) or pending. The section starts with
"Estado según el código de `<rama>` (<SHA>)". In update mode, re-verify every `file:line`
citation of the modern code: lines move.

## Step 7 — Write the sheet

Write `.vscode/docs/legacy/<feature>.md` (path from the `Ficha` column of `## Features`) with this
structure, in Spanish:

```markdown
# <feature> — ficha legacy

Fuentes: `<repo legacy API>` <versión>, `<repo legacy services>` <versión>.

## Endpoints

### <MÉTODO /ruta>

| Header | Requerido | Si falta |
|---|---|---|
| `<header>` | sí / no | <status> `<código>` (`<archivo>:<línea>`) |

Body: `<Clase>` → `data` (`<ClaseDatos>`): <campos> (`<archivo>:<línea>`)
Respuesta 200: `<Clase>` → <campos>
Errores: `<Excepción>` → <status> (`<archivo>:<línea>`)

## Flujo

`<Controller>` → `<Impl>.<método>` → `<Adapter>` → <service> → <llamada al backend>

## Reglas del dominio

| Regla | Service / clase | Qué hace |
|---|---|---|

## Primitivas

## Configuración y mensajes

## Dependencias externas

| Import | Equivalente moderno |
|---|---|

## Estado en <proyecto>

| Pieza legacy | Moderno | Estado |
|---|---|---|

## Pendientes
```

`Primitivas` and `Configuración y mensajes` are written per `reference/mq-as400.md`; with
another backend they say "No aplica". If a section does not apply, write "No aplica" instead
of omitting it.

Then update the `Ficha` column of `## Estado por feature` in the guide with the link to the
sheet.

---

## Never invent

- Every layout, header, error code and rule comes from a cited line of code.
- If a datum cannot be verified (a class from a library without sources, configuration that is
  not in the legacy configuration repo), write it as `[PENDIENTE: <qué falta>]` in the
  `Pendientes` section; do not complete it by analogy with another command.
- Do not deduce framework behavior ("the legacy framework did it by default"): only what the
  legacy code does, with its citation. Never record a filter or a rule created by assuming a
  default behavior the code did not use.
- Do not propose how to migrate it: that is `/migrate-feature`.
- Derived artifacts (Postman collections, README files) are not a reference for behavior.

## Style

- The sheet is in Spanish with accents; at the end check that it has no `U+FFFD` characters.
- Class, field, header and key names exactly as in the code.
- No mention of tools or of how the sheet was generated.

## Final output

- Path of the sheet written or updated.
- One line per endpoint surveyed.
- List of `[PENDIENTE]` items and of dependencies without a modern equivalent, saying which
  endpoints each one blocks (or `ninguno` if it is informative only).
