---
name: adr
version: 1.0.0
description: |
  Records architectural decisions as numbered ADR files in .vscode/docs/adr/ (one per decision,
  in Spanish: contexto, decisión, alternativas, consecuencias) and keeps an index README.
  Also answers "why did we choose X" from existing ADRs.
trigger: /adr
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
---

# /adr

Capture a decision when it is made. One ADR per decision, short enough to read in two minutes. Files live in `.vscode/docs/adr/` by default; if the project's `.vscode/CLAUDE.md` names another ADR folder, use that one.

Usage: `/adr <decisión>` para registrar una; `/adr ¿por qué X?` para buscarla en los ADR existentes.

## Record a decision

1. Identify the single choice being made. Skip trivial ones (naming, formatting).
2. Gather context, constraints and the alternatives that were weighed; ask the user for anything missing instead of inventing it.
3. Number it: scan `.vscode/docs/adr/` for `NNNN-*.md` and take the next number (4 digits). Slug: kebab-case title.
4. Show the draft and wait for approval. Only then write `.vscode/docs/adr/NNNN-<slug>.md`. Create the folder and the index on first use.
5. Append a row to `.vscode/docs/adr/README.md`.

A decision recorded after the fact keeps its original date and says so in the context.

## Format (Spanish)

```markdown
# ADR-NNNN: <título>

**Fecha**: YYYY-MM-DD
**Estado**: propuesta | aceptada | obsoleta | reemplazada por ADR-NNNN
**Participantes**: <quiénes decidieron>

## Contexto
2-5 sentences: situation, constraints, forces. Max 10 lines.

## Decisión
1-3 sentences, present tense ("Usamos X").

## Alternativas
One block per alternative: ventajas, desventajas, por qué se descartó.

## Consecuencias
Qué se vuelve más fácil, qué más difícil, riesgos y su mitigación.
```

Index `README.md`:

```markdown
# Registro de decisiones de arquitectura

| ADR | Título | Estado | Fecha |
|-----|--------|--------|-------|
| [0001](0001-<slug>.md) | <título> | aceptada | YYYY-MM-DD |
```

## Rules

- Be specific ("Usar Prisma", not "usar un ORM"); the why matters more than the what.
- Never omit alternatives; "we just picked it" is not a rationale.
- Lifecycle: propuesta, aceptada, then obsoleta or reemplazada. A replaced ADR links its replacement and its status is updated in the index.
- Never rewrite an accepted ADR to change the decision; write a new one that supersedes it.

## Read existing ADRs

When asked "why did we choose X": read the index, then the matching ADRs, and answer from Contexto and Decisión. If the folder or a match does not exist, say so and offer to record it.
