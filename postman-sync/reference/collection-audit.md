# Collection audit

How to compare a collection against its code, and how to change it safely through the
Postman MCP tools.

## Finding the real routes

Check how the service declares routes before grepping for annotations — a router driven
by OpenAPI files has no `@GetMapping` at all.

| Stack | Routes | Base path |
|---|---|---|
| Spring Boot | `@RequestMapping`/`@GetMapping`… on `@RestController` classes | `server.servlet.context-path` in `application*.properties`/`.yml` |
| Spring / jPOS with OpenAPI router | `paths:` in the OpenAPI yaml loaded by the router (look for the router config class, `x-action`/`x-txname` extensions) | context path or the spec `servers` |
| ASP.NET | `[Route]`, `[HttpGet("...")]`, minimal-API `Map*` | `UsePathBase(...)` in `Program.cs`, then `api/v{n}` |
| Node (Express/Nest) | router files / decorators | app prefix |

Also check:

- the checked-out branch vs the main/develop branch — report controllers that exist only
  on an unmerged branch instead of adding them;
- filters that enforce headers (API key, channel id, trace id) and body envelopes
  (e.g. bodies wrapped in `{"data": {...}}`), so new requests send what the service
  actually requires;
- health-only or empty services: not worth a collection.

## What to report per collection

1. Missing endpoints: method + full path, controller `file:line`, request DTO class.
2. Stale requests: endpoint gone, or method/path changed — old → new.
3. Clear body/query mismatches with the current DTO (cite the file).
4. Literal credentials (location only, never the value).
5. Stale descriptions (branch names, local paths, template text).

## Building new requests

Match the collection's existing style: same base URL variable, same folder grouping
(by resource), same naming language, same header set (values as variables). Bodies come
from the DTO fields; test data uses obvious sample values, card numbers only as a
variable. Path ids use a variable (`{{customerId}}`) rather than a literal.

## MCP tool gotchas

- `patchCollection` **replaces the whole `variable` list** — always resend every variable
  to keep. It cannot merge; omitting one deletes it.
- Never `putCollection` an existing collection: it replaces everything, including scripts,
  saved examples and request IDs.
- `updateCollectionRequest` is a PATCH on one request (url, headerData, rawModeData,
  queryParams, events, name). Events merge by `listen` type; send `exec: []` to clear one.
- Moving a request between collections: create the target folder, then
  `transferCollectionRequests` with `mode: move` (keeps the request id).
- `patchEnvironment` accepts only one op type per call (all `replace` or all `add`), and
  paths are by index (`/values/N/value`) — fetch the environment first to get indexes.
- Calls can exceed the client timeout and still succeed. Before retrying, re-fetch and
  check; never create duplicates.
- Importing a large collection or an OpenAPI file: ask the user to drag the file into
  Postman → Import (the YAML import generates the collection), then rename it. Passing
  tens of KB through a tool call means retyping it.
- Large `getCollection` results are saved to a file by the harness; parse that file with
  a script instead of reading it into context.
