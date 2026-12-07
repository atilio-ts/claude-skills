# <feature> — estado

Endpoints: `<MÉTODO /ruta>`
Rama: `feature/<feature>`   Base: `<rama>` @ <sha>
Repo de contratos: `<ruta>` (rama `feature/<feature>`, sale de `<rama>`)

| Etapa | Estado | Fecha | Notas |
|---|---|---|---|
| 0 Preparación | ⬜ | | Ficha `.vscode/docs/legacy/<feature>.md` y historia `user-story.md` |
| 1 Rama | ⬜ | | |
| 2a Plan (G1) | ⬜ | | `plan.md`; sub-planes `plan-<n>-<tema>.md` si hay |
| 2b Primitivas | ⬜ | | `primitivas/<Comando>.md`, una por comando |
| Commit 1: <tema> — 2c Implementación | ⬜ | | |
| Commit 1: <tema> — 3 Pruebas | ⬜ | | |
| Commit 1: <tema> — 4 Revisión (G2) | ⬜ | | `review.md`, `review/<n>-*.md` |
| Commit 1: <tema> — 5-6 Commit (G3) | ⬜ | | SHA |
| 7 Contratos (G4) | ⬜ | | `contratos.md` |
| 8 Revisión final | ⬜ | | `delivery-checker` y `review/final-paridad.md` |
| 9 Push (G5) | ⬜ | | API y contratos |

Leyenda: ⬜ pendiente, 🔄 en curso, ✅ hecho, ⛔ bloqueado.

Una fila de commit por cada commit del plan (`Commit <n>: <tema>`), con sus cuatro etapas. Al
cerrar cada etapa se anota la fecha y, si hubo commit, su SHA; si el SHA cambia por un amend o un
rebase, se actualiza y se deja el anterior entre paréntesis.

Verificaciones en homologación (no bloquean): `<lista>`.
