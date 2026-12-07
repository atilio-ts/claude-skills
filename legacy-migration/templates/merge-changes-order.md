# Merge Order — <proyecto> + repo de contratos

Ramas que se suben y en qué orden. Cada feature parte de la última rama pendiente de la Merge
Queue (o de `<rama base>` si no hay ninguna) y se mergean a `<rama base>` una a una en el orden de
la tabla. Cada rama de la API tiene su par con **el mismo nombre** en el repo de contratos
(`<ruta>`).

Flujo de promoción:

- API: `feature/*` / `fix/*` → `<rama>` → `<rama>` → `<rama>`
- Contratos: `feature/*` → `<rama>` → `<rama>` → `<rama>`

## Estado actual (<fecha>)

```
API (<proyecto>)
origin/<rama base>    (<sha>)
feature/<feature>     (<sha>)   <estado: pusheada, N commits sobre <rama>>

Contratos (<ruta>)
origin/<rama base>    (<sha>)
feature/<feature>     (<sha>)   <estado>
```

## Merge Queue

| Orden | Rama | Sale de (rama @ commit) | API | Contratos | Estado | Notas |
|---|---|---|---|---|---|---|
| 1 | `feature/<feature>` | `<rama base>` @ <sha> | <sha> | <sha> | <local / pusheada / merged> | <qué lleva> |

## Reglas

1. Agregar la rama a la tabla **antes** de empezar a trabajar en ella, con la rama y el commit de
   los que sale (`git merge-base <rama> <base>`).
2. La base de una rama nueva es la última rama de la tabla que no esté `merged`; si todas lo
   están, `<rama base>`.
3. Se mergea en el orden de la tabla. El contrato se mergea junto con su rama de la API.
4. Si una rama anterior recibe cambios, rebase en cascada de las siguientes.
5. Los tests del proyecto en verde antes de pedir review.
6. No reescribir historia ya pusheada sin permiso.
7. Sin repo de contratos, la columna Contratos queda en `pendiente (sin repo)`; cuando exista, se
   crean las ramas de contratos de todas las filas pendientes.

## Change Log

| Fecha | Rama | Cambio |
|---|---|---|
| <fecha> | `feature/<feature>` | Alta en la tabla |
