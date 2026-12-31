---
name: handoff
version: 1.0.0
description: |
  Closes a session or passes the work to another one: verified state (done, pending, not
  checked) plus a self-contained prompt to paste in a new session. Use for "dame un prompt
  para otro agente", "seguimos en otra sesión", "¿ya está todo?", "¿falta algo?".
trigger: /handoff
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash
---

# /handoff

Answers "is everything done?" with facts and, when the work continues elsewhere, writes the
prompt that lets a new session start without this conversation.

## Usage

```
/handoff                       # state + prompt for whatever is still pending
/handoff cierre                # state only ("¿ya está todo?", "¿falta algo?")
/handoff probar fase por fase  # state + prompt for that specific task
```

---

## Step 1 — Read the argument

- `cierre`, or a question such as "¿ya está todo?": state only, stop after Step 3.
- Any other text: the task the prompt must cover. Leave other pending work out of the prompt
  and list it in the state.
- Nothing: state, plus a prompt for everything still pending.

## Step 2 — Verify the state

Check it now; do not answer from memory of the conversation:

- `git status -sb` and the last commits of every repo touched in the session: uncommitted
  files, unpushed commits, changes that belong to someone else.
- Every request the user made in the session, including the small ones in the middle of a
  longer message: done, pending or dropped.
- Background agents or commands still running.
- What was tested and how. "Should work" counts as not checked.

Read-only: this skill never edits, commits or pushes.

## Step 3 — Report the state

In the user's language, everyday words, only the groups that have content:

- **Hecho:** result, not process. Commit hash when there is one.
- **Falta:** what is pending and who has to do it.
- **Sin verificar:** what was not tested, and the risk.

If nothing is pending, say it in the first line and stop there. In state-only mode, stop here.

## Step 4 — Write the prompt

One code block, ready to paste. The reader has none of this conversation, so include only
what they cannot find out alone:

1. Goal in one or two sentences, and the folder to open.
2. State: what is done (commit, branch, files) and what is not.
3. Decisions already taken and why, so they are not reopened.
4. Steps still to do, with exact paths.
5. Limits: what not to touch, what needs approval. Commits and pushes always need it.
6. How to verify the result.

Point to files instead of copying them. Mark inferences as such. Never include secrets,
and never invent a path, command or decision: check each one before writing it.

Example:

```text
Abrí ~/Projects/<PROJECT>, rama <BRANCH>.

Objetivo: terminar el endpoint POST /v1/refunds. El plan aprobado está en
.vscode/temporary/<TASK>/plan.md.

Hecho: dominio y repositorio, commit <SHA>. Tests en verde.
Falta: controller y test de integración (pasos 3 y 4 del plan).

Decidido: un reembolso parcial devuelve 200, no 202, porque el cobro es síncrono.

Límites: no toques las migraciones ya aplicadas. No hagas commit ni push sin mi aprobación.

Verificación: ./gradlew test, y un reembolso parcial en local.
```

If the prompt depends on uncommitted changes, say so above the block: a session in another
clone or worktree will not see them.
