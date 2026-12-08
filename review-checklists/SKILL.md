---
name: review-checklists
version: 1.0.0
description: |
  Stack-specific review checklists (Java/Spring/Quarkus, .NET, React, TypeScript/JavaScript),
  plus cross-cutting ones for payment pipelines and silent failures. Reads only the
  references that match the files of the diff. Used by the reviewer agent; also usable alone.
trigger: /review-checklists
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash
---

# /review-checklists

Report-only. Never edit, stage or commit. Each reference is a checklist grouped by severity; apply it to the diff. Never invent a finding: every finding points to a line you read.

## Steps

1. List the changed files (`git diff --cached --name-only`, else `git diff --name-only`, or the range the user names).
2. Read only the references that match:

| Diff touches | Read |
|---|---|
| `*.java`, `pom.xml`, `build.gradle*` | `reference/java.md` |
| `*.cs`, `*.csproj` | `reference/dotnet.md` |
| `*.tsx`, `*.jsx`, React imports | `reference/react.md` and `reference/typescript.md` |
| `*.ts`, `*.js`, `*.mjs` | `reference/typescript.md` |
| money or amounts, state transitions, retries, queues, consumers, or files of a payment pipeline | `reference/payments.md` |
| any code change | `reference/silent-failures.md` |

3. For Java, read the build file first to decide Spring or Quarkus; apply the matching tagged rules only. If both or neither appear, say so.
4. Read the code around each hunk before flagging: callers, tests, config. A check is a prompt to look, not proof of a defect.
5. Project rules in `.vscode/CLAUDE.md` win over any check here.

## Usage

`/review-checklists [rango]` — sin rango usa el diff staged. Lo usa el agente `reviewer` en cada revisión.

## Output

Use the caller's output format (the `reviewer` agent defines it). Used alone, use the `reviewer` format: `N. [crítico|alto|medio|bajo] ruta:línea — problema. Arreglo.` Escalate any critical security hit to `/sec-audit`.

Example: `1. [alto] src/payments/RetryJob.java:42 — reintenta el cobro sin clave de idempotencia. Verificar la clave antes de llamar al procesador.`
