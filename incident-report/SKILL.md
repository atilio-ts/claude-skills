---
name: incident-report
version: 1.0.0
description: |
  Structure for a production incident analysis: symptom, timeline, cause with evidence,
  impact, measures and the data still missing. Use when writing up what happened in a
  production problem, a stuck process or a client-reported failure, before drafting the
  email or story that reports it.
trigger: /incident-report
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash
  - Write
---

# incident-report

Writes the analysis of an incident as a Markdown file the team can act on and the email
or story can be drafted from. Output in Spanish.

## Usage

`/incident-report [ruta-de-evidencia...]` — evidence can be log files, folders, screenshots
or a description in the prompt.

## Rules

- Facts first, cited: every claim about the system points to a log line (quoted exactly,
  with timestamp) or to `archivo:línea` in the code.
- Mark inferences as inferences ("parece", "probablemente") and say what would confirm them.
- Quantify: counts, sizes, durations, time windows. Never "varios" or "mientras dure".
- Don't name a person as the suspect of a manual action; write "otro servicio o alguien
  manualmente".
- Production actions are proposals for whoever has access; never assume the team runs them.

## Structure

Write to the path the caller gives, or `.vscode/temporary/incidentes/<YYYY-MM-DD>-<slug>/analisis.md`.

```markdown
# <Sistema>: <síntoma en una línea>

**Estado:** abierto | mitigado | resuelto · **Confianza en la causa:** alta | media | baja

## Qué pasa
Dos o tres oraciones: qué se observa, desde cuándo, a quién afecta.

## Línea de tiempo
| Hora | Evento | Evidencia |

## Causa
Cadena causa → efecto, con las líneas de log y `archivo:línea` que la prueban.
Hipótesis descartadas y por qué (una línea cada una).

## Impacto
Lo que realmente duele: procesos frenados, reintentos, demoras, datos afectados, con números.

## Medidas
- Inmediata (quién la ejecuta, qué riesgo tiene).
- Corrección en código (archivo, cambio, test que la cubre).
- Prevención (alerta, límite, validación).

## Falta confirmar
- Dato faltante → quién puede darlo.

## Referencias
Archivos, carpetas, IDs, rutas de log.
```

Reply with the file path and the cause in two sentences.
