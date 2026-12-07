---
name: personal:postman-sync
version: 1.0.0
description: |
  Keeps Postman collections and environments in sync with the code of the repos they
  belong to. Maps each collection to its repo, compares requests against the real routes
  and DTOs (missing endpoints, stale paths, wrong bodies), applies one naming convention
  to collections, environments and variables, completes every environment with the
  variables its collection uses (recovering values from old collections, properties,
  deploy configs and repo env files), types credentials as secret, and verifies nothing
  is left undefined. Default scope is the current repo; --all audits the whole workspace.
  Use when the user asks to sync, update, clean up, rename or standardize Postman
  collections or environments, or to check whether they match the code.
trigger: /postman-sync
allowed-tools:
  - Read
  - Write
  - Glob
  - Grep
  - Bash
  - Agent
  - SendMessage
  - AskUserQuestion
  - ToolSearch
---

# /postman-sync

Sync Postman with the code: the right collection per repo, every route covered, one
naming convention, and environments that define every variable the collection uses.

Postman is changed through the Postman MCP tools. Repo files are only touched when the
user explicitly picks that direction, and never committed.

## Usage

```
/postman-sync                     # current repo: its collection(s) and environments
/postman-sync --all               # whole workspace: every collection and environment
/postman-sync --envs-only         # skip the code comparison, only standardize environments
/postman-sync --dry-run           # report what would change, write nothing
```

Flags combine (`--all --dry-run`). Parse them from the invocation text first.

## Rules that apply to every step

- **Never invent.** Endpoints, hosts, ports, context paths and credentials come from the
  code, deploy config, repo files or the previous Postman state. If a value has no
  source, leave it empty and list it in the report. Never create an environment for a
  deployment that isn't already in Postman or in a repo env file.
- **Backup before the first write**, every run (Step 2). Every destructive action
  (delete a request, collection or environment; overwrite a non-empty value) needs the
  user's explicit OK, listed item by item.
- **Edit in place, request by request.** Never replace a whole collection: it drops
  scripts, examples and IDs. See `reference/collection-audit.md` for the MCP tool gotchas.
- **Never print secret values** in chat or reports. Say `<loaded, N chars>`.
- **Repos are read-only** unless the user chooses repo-side sync in Step 4. Changes stay
  uncommitted; the user commits.

---

## Step 1 — Resolve scope and conventions

1. Parse flags. Without `--all`, the scope is the current git repo (and its monorepo
   modules, if a module has its own service).
2. Load the conventions from the user's memory
   (`~/.claude/projects/<project-dir>/memory/`, look for a postman organization note):
   workspace id, scope prefixes (e.g. `<CLIENT>.`, `personal.`), repo families, and the
   repo → collection map.
3. If anything is missing, ask in one round (max 3 questions): the workspace, the scope
   prefix for this repo, and whether the repo belongs to a family of related repos.
   Save the answers as a `project` memory and tell the user where.
4. Read `reference/conventions.md` now — every later step applies it.

## Step 2 — Backup

Fetch every collection in scope (full model) and every environment, and save them as JSON
under the session scratchpad (`postman-backup-<date>/<uid>.json`). Large tool results are
saved to a file by the harness — copy that file instead of retyping it. Validate each one
with `json.load` and print name + request count. Stop if any backup fails.

## Step 3 — Map collections to repos

Build a table: collection → repo path → how routes are defined → repo Postman file (if
any) → matching environments. Include:

- collections with no repo (ask the user: keep, rename, delete);
- repos with an API but no collection (only create one if the user asks — a repo with
  only a health check or no endpoints is not worth a collection);
- duplicates and obvious leftovers (names with `OLD`, `Copy`, template defaults).

Present the table and the proposed renames before writing anything.

## Step 4 — Decide the source of truth per collection

| Situation | Action |
|---|---|
| Repo has `postman/*.postman_collection.json`, cloud matches | Nothing to sync |
| Repo file and cloud differ | Show the diff per request and **ask** which way to sync: cloud ← repo, repo ← cloud (uncommitted), or leave as is |
| Cloud has requests the repo file lacks | Never overwrite the cloud blindly — show them first |
| No repo file | The cloud collection is the source, compared against the code in Step 5 |

## Step 5 — Compare each collection against the code

Skip with `--envs-only`. Read `reference/collection-audit.md` now. For each collection,
in parallel subagents (one per collection or pair, read-only), produce:

1. endpoints in code missing from the collection (method, path, controller file:line,
   request DTO);
2. requests whose endpoint is gone or whose method/path changed;
3. bodies or query params that don't match the current DTO (clear cases only);
4. literal credentials in headers, bodies or auth.

Show the consolidated findings and the proposed changes. Apply only after the user's OK.

## Step 6 — Apply collection changes

Delegate to one executor subagent per collection (or one for the whole run), with the
conventions and the approved change list in its prompt. It must stop after each phase
and report; you review the report against the backup before telling it to continue.
Order: renames → path/body fixes → new requests → deletions → variable renaming →
collection-level variable cleanup.

## Step 7 — Environments

Read `reference/environments.md` now. Rename in place, rekey to camelCase, add the
variables each collection uses, type secrets, then load values from the recovery sources
listed there. Same executor/review loop as Step 6.

## Step 8 — Verify

For every collection in scope:

- every `{{var}}` used (excluding `{{$dynamic}}` and script-set variables) is an enabled
  collection constant or exists in **every** one of its environments;
- no secret-like variable is typed `default`;
- every collection and environment name follows the convention;
- request counts match the backup plus/minus the approved additions/deletions.

Re-fetch live at least one environment and one collection yourself instead of trusting
the subagent's computed state.

## Step 9 — Report

End with this shape, in the user's language:

```
## Postman sync — <scope>

| Collection | Changes | Environments |
|---|---|---|
| <scope>.<repo> | +3 endpoints, 2 paths fixed, 1 request removed | local, dev, hml |

**Loaded values:** <env>: apiKey <loaded, 36 chars> (source: deploy config), ...
**Still empty (no source):** <env>.<var> — reason
**Not verified:** <what was computed but not re-fetched or not called against a server>
**Pending:** <repo files out of sync, items the user deferred>
```

Mention that the scratchpad backups may contain credentials and can be deleted.

With `--dry-run`, stop after Step 5 (or Step 3 with `--envs-only`) and output the same
report as a plan.
