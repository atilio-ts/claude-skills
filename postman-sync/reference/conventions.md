# Conventions

Apply these to every collection, environment and variable the skill touches. The scope
prefixes and families come from the user's memory (SKILL.md Step 1), never from this file.

## Collection names

`<scope>.<repo>` in lowercase with dashes. Related repos share a family segment so they
sort together: `<scope>.<family>.<repo>`.

| Repo | Collection |
|---|---|
| `orders-api` (standalone) | `<scope>.orders-api` |
| `payments` legacy monolith, module `ledger` | `<scope>.payments.ledger` |
| rewrite of the same family | `<scope>.payments-modern.ledger` |
| a mock that belongs to a family | `<scope>.identity.users-mock` |
| personal side project | `personal.<repo>` |

Keep an existing name if it already follows the rule. Collection descriptions say what the
service covers, in the collection's existing language — no branch names, local paths or
template boilerplate.

## Environment names

`<emoji> <collection>.<env>`, one environment per collection per deployment that really
exists.

| env | emoji | meaning |
|---|---|---|
| `local` | 💻 | service run from the IDE / CLI |
| `local-docker` | 🐳 | service run with docker compose |
| `dev` | 🛠️ | development deployment |
| `hml` | 🔍 | homologation / QA / staging — always named `hml` |
| `prd` | 🚨 | production |

The emojis differ by shape, not color, and the env name is also written out, so the
scheme works for color-blind users. Example: `🛠️ <scope>.orders-api.dev`.

An environment shared by several deployments (e.g. one holding a dev and an hml URL) keeps
the collection name without emoji or env suffix.

## Variables

- **camelCase**: `base_url` → `baseUrl`, `api_key` → `apiKey`, `channel_id` → `channelId`,
  `x-trace-id` → `xTraceId`, `aws.url.dev` → `awsUrlDev`. Only the case changes, never the
  meaning (`transactionId` and `traceId` stay different variables).
- **Header keys are not variables**: the header `id_trace` keeps its name; only its value
  `{{id_trace}}` becomes `{{idTrace}}`.
- **One base URL variable**: `baseUrl`. URLs built from `{{server}}:{{port}}` become
  `{{baseUrl}}` with `baseUrl = http://<server>:<port>`. Keep a context-path variable only
  if the collection already separates it.
- **Where values live**: per-deployment values (base URL, host, port, credentials,
  channel ids that vary) go in environments. The collection keeps only constants
  (`apiVersion`, `apiPathPrefix`, fixed test fixtures). Remove collection variables that
  reference themselves (`baseUrl = "{{baseUrl}}"`) or duplicate an environment variable.
- **Secrets**: any key, token, password, private key, signature or card number is type
  `secret` in environments. Never leave a credential as a literal in a request — replace
  it with a variable and move the value to the environments.
