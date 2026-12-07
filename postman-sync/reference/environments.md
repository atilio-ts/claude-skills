# Environments

Standardize the environments of every collection in scope, without inventing any.

## 1. Inventory

For every environment: name, id, keys, and whether each value is empty. For every
collection: the `{{var}}` it uses (URLs, headers, bodies, auth, scripts), the ones set by
scripts (`pm.environment.set`, `postman.setEnvironmentVariable`), its collection
variables, and the environments that belong to it (by name and variable overlap). List
the variables a collection uses that no matching environment defines.

## 2. Rename and rekey in place

- Rename existing environments to `<emoji> <collection>.<env>` (see `conventions.md`).
  Renaming in place keeps the id and every value the user already loaded.
- Rekey to camelCase with `patchEnvironment` replace ops on `/values/N/key` — values never
  pass through the agent. Merge `server` + `port` into `baseUrl`.
- QA and HML are the same environment: name it `hml`.
- Add every missing variable the collection uses (empty if no source), type credentials
  `secret`, and remove stray keys (empty key names, unused leftovers) after checking the
  value is not the only copy of a credential.
- Create an environment only when the collection has none at all (a `local` one) or the
  repo already has an env file for that deployment. Never create dev/hml/prd that don't
  exist yet.

## 3. Recover values

For every variable still empty, look in this order and record the source:

| Source | What it gives |
|---|---|
| The old collection backup | literals that were replaced by variables (api keys, tokens, sample ids, card references, kids/keys) — diff each request old vs new by request id |
| The old environment backup | values that should have survived a rename |
| `application*.properties` / `.yml` | defaults in `${ENV_VAR:default}` → `local`; ports and context paths for `baseUrl` |
| Deploy parameters per branch (e.g. `deploy_parameters.json`, helm values) | `develop` → dev, `homologation` → hml, `master`/`main` → prd |
| `docker-compose*.yml` | `local-docker` values and ports |
| Repo `postman/*.postman_environment.json` | values per deployment, matched by name |
| API spec examples | header examples such as a user id |

Gateway hosts for dev/hml/prd may follow a pattern visible in other environments of the
same workspace — reuse it only when it is confirmed there, and say the URL was not called.

Values that are generated at runtime (login tokens, SRP values, the last created
resource id) stay empty. Never overwrite a non-empty value.

Some `.properties` files are latin-1; read them with that encoding.

## 4. Credentials

The user must authorize loading credentials before you read them. Read them with the
file tools or a script that writes them straight into the `patchEnvironment` call; never
echo them in chat or reports. If a permission check blocks reading a credential, stop and
tell the user where the value is (file and key) instead of working around the block.
