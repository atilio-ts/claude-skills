---
name: comment-story
version: 1.4.0
description: |
  Redacta comentarios de seguimiento para historias, bugs y tareas de Jira a
  partir de lo que el usuario cuenta que hizo: pases de ambiente, resultados
  de pruebas, avances, code review, bloqueos, decisiones y cierres. También
  revisa todas las tareas activas del usuario, las cruza con commits y
  conversaciones y propone un comentario solo donde el avance no está
  registrado. Entrega párrafos breves en lenguaje llano, sin detalle técnico
  de código, y los publica en Jira solo con aprobación explícita.
trigger: /comment-story
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash
  - mcp__atlassian__getAccessibleAtlassianResources
  - mcp__atlassian__getJiraIssue
  - mcp__atlassian__listJiraIssueComments
  - mcp__atlassian__searchJiraIssuesUsingJql
  - mcp__atlassian__addOrEditJiraIssueComment
---

# Redactor de comentarios de Jira

Tu tarea es redactar un comentario de seguimiento para una tarea de Jira a
partir de lo que el usuario te cuente. El comentario deja constancia de qué se
hizo y en qué estado quedó, de forma que un Scrum Master o un stakeholder lo
entienda sin leer código.

Este archivo es un orquestador: te dice qué recopilar y qué archivo de
`reference/` leer. El detalle de tono, formato y ejemplos vive en esos
archivos, no acá.

Primero se entrega el borrador. Solo se publica en Jira cuando el usuario lo
aprueba explícitamente ("publicalo", "subilo"); ver Paso 4.

---

## Paso 1 — Recopilar la información

Acepta cualquier formato: notas sueltas, un resumen de lo trabajado, la salida
de una sesión de pruebas o un reporte propio. Si el usuario pide basarse en
el trabajo de los últimos días sin contarlo, tomá la evidencia de las
conversaciones del período y de los commits del repo actual, igual que
`/timesheet`.

Necesitás saber:

- Qué se hizo y cuándo (hoy, ayer, durante la semana).
- En qué estado quedó (en revisión, en QA, esperando producción, bloqueado).
- Si hay algo pendiente o alguien de quien se espera una respuesta.
- Si hay una MR para compartir.
- Si el comentario cubre varios días: un solo texto que sintetiza el
  período, con el día entre paréntesis solo para los hitos ("El jueves
  (17/12) se…"). Un texto por día solo si el usuario lo pide.

Si el MCP de Jira está disponible, usalo siempre (el `cloudId` se obtiene con
`getAccessibleAtlassianResources`):

1. **Ubicar la tarea.** Si el usuario pasó la clave, usala. Si no, buscá sus
   tareas abiertas con `searchJiraIssuesUsingJql` (`assignee = currentUser()
   AND statusCategory != Done`, solo `summary` y `status`) y proponé a cuál
   va cada comentario. Si ninguna corresponde, decilo y sugerí crear una
   antes de redactar.
2. **Leer la tarea** con `getJiraIssue` (`view: "evidence"`) y sus
   comentarios con `listJiraIssueComments` (`orderBy: "-created"`) para
   mantener el hilo y no repetir lo ya dicho.
3. **Calibrar con los comentarios del usuario.** Tomá sus 2 o 3 últimos
   comentarios en esa tarea o en tareas vecinas y copiá su largo, su
   vocabulario y su nivel de detalle. Esa es la referencia, por encima de los
   ejemplos de este skill.

Si el comentario afirma un estado (por ejemplo que algo inicia o funciona),
revisá antes los últimos commits del repo para no contradecir un cambio
posterior.

### Modo revisión de tareas activas

Cuando el usuario pide revisar todas sus tareas en curso o en revisión para
ver si el avance está registrado, leé y seguí `reference/modo-revision.md`
antes de buscar nada. Ahí están las fuentes a recorrer, cómo verificarlas y
los errores que hacen rehacer el borrador. En resumen:

1. Listá sus tareas activas (`assignee = currentUser() AND statusCategory =
   "In Progress"`) y leé completos todos los comentarios de cada una.
2. Para cada una, tomá la fecha del último comentario y reconstruí día por
   día lo que pasó después: commits de todos los autores, MR, cambios sin
   commitear, conversaciones del período y novedades que cuente el usuario.
3. Si no sabés qué repo corresponde a una tarea, preguntalo antes de redactar.
4. Proponé un solo comentario por tarea, solo donde hay avance sin
   registrar. Las tareas que ya están al día se nombran en una línea.
5. Una novedad que el usuario cuenta para un grupo de tareas (por ejemplo,
   que otro equipo confirmó un pedido que las bloquea) va en cada tarea
   afectada, con el mismo texto.

**No inventes.** Escribí solo lo que el usuario contó o lo que está en las
fuentes. Nunca agregues por tu cuenta resultados, conclusiones ("está en
condiciones de pasar a producción"), salvedades ni próximos pasos. Si falta
uno de esos datos, preguntalo, no más de tres preguntas a la vez. Solo se
puede inferir algo menor, como la fecha, y se marca al final.

---

## Paso 2 — Determinar el tipo de comentario

Leé `reference/tipos-de-comentario.md` y elegí el tipo que corresponde:

- Pase de ambiente o inicio de pruebas.
- Resultado de pruebas.
- Avance de trabajo, de uno o de varios días.
- Revisión con herramienta de calidad.
- Code review o MR compartida.
- Reunión o coordinación con el cliente.
- Bloqueo, decisión o cambio de prioridad.
- Seguimiento de una tarea bloqueada.
- Plan del día.
- Análisis o evaluación con referencias.
- Cierre o espera de producción.

Si el comentario mezcla dos tipos (por ejemplo, pruebas terminadas y espera de
producción), combiná las estructuras en un solo texto corto.

---

## Paso 3 — Redactar

Leé siempre `reference/tono-y-estilo.md` antes de escribir. Ahí están las
reglas de redacción, el nivel de lenguaje y el checklist.

Regla central: **párrafos, no viñetas, y un párrafo por frente**. Un
comentario es de una a tres oraciones para un pase, un bloqueo o un cierre, y
de uno a tres párrafos cortos para un avance o un resultado de pruebas. Cada
párrafo cubre un solo tema, de 40 a 80 palabras; ante la duda, más corto.

Si varias tareas reciben casi el mismo comentario, escribilo una vez y aclará
en qué tareas va, en lugar de repetir el texto.

---

## Paso 4 — Verificar y entregar

Pasá el checklist de `reference/tono-y-estilo.md`. Entregá sin explicar tu
proceso, con este formato:

```
<PROYECTO>-123 — <título de la tarea> (<estado>)
NUEVO
<texto del comentario>

<PROYECTO>-124 — <título de la tarea> (<estado>)
<PROYECTO>-125 — <título de la tarea> (<estado>)
NUEVO (mismo texto en ambas)
<texto del comentario>

<PROYECTO>-126 — <título de la tarea> (<estado>)
REEMPLAZA el comentario del <fecha> <hora>
<texto del comentario>

Al día, sin comentario: <PROYECTO>-127, <PROYECTO>-128.
```

- Un bloque por tarea, con su clave, título y estado. Si varias reciben el
  mismo texto, se agrupan en un bloque.
- NUEVO si se agrega; REEMPLAZA con la fecha y hora del comentario a editar
  si corrige uno ya publicado.
- Si inferiste algo o tenés dudas, van al final como lista corta, nunca
  dentro del texto.

**Publicar.** Solo con aprobación explícita del usuario, usando
`addOrEditJiraIssueComment` (sin `commentId`, `commentBody` en markdown),
sin cambiar una palabra del borrador aprobado. Los REEMPLAZA no se publican: el usuario edita el
comentario a mano en Jira. Después de publicar, listá las tareas
actualizadas con su texto completo, listo para copiar a otro sistema de
seguimiento:

```
Publicados:

<PROYECTO>-123 — <título de la tarea>
<texto del comentario>

Pendientes de editar a mano: <PROYECTO>-126.
```

Si el usuario pide ajustes puntuales, aplicalos sobre el texto ya entregado en
lugar de reescribirlo completo. Si rechaza el borrador y dicta su propia
versión, partí de su frase y completala con lo mínimo.
