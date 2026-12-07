# Pendientes

Pendientes de código y de decisión que cruzan varias features. Los de una sola feature van en su
carpeta (`plan.md`, `review.md`). Cuando un pendiente se resuelve, se tacha con la fecha y la rama
en que se aplicó; no se borra hasta que esa rama se mergea.

## Pendientes de código — <tema>

Contexto: `.vscode/docs/<archivo>.md`.

- [ ] **<Título corto>.** Qué falta, dónde y qué lo desbloquea.
- [x] **<Título corto>.** Aplicado el <fecha> en `<rama>`.

## Pendientes de decisión — <tema>

Cada decisión lleva sus opciones con el efecto concreto de cada una y cuál se recomienda.

- **Qué hay que decidir.** Qué hace hoy el legacy (`archivo:línea`).
  - *Opción A:* qué responde la API, qué cambia para el cliente, costo.
  - *Opción B:* qué responde la API, qué cambia para el cliente, costo.
  - **Recomendación:** <opción> porque <motivo>.
  - **Decide:** <quién>.
