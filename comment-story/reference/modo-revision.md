# Modo revisión de tareas activas

Se usa cuando el usuario pide revisar todas sus tareas en curso o en revisión
y proponer comentarios donde el avance no quedó registrado. El objetivo es
que el borrador salga bien a la primera: completo, verificado y con la forma
de los comentarios que el usuario ya escribió.

## 1. Leer Jira completo

- Listá las tareas activas con `searchJiraIssuesUsingJql` (`assignee =
  currentUser() AND statusCategory = "In Progress"`), con `summary`,
  `status`, `updated` y `comment`.
- La búsqueda trunca los comentarios. Para cada tarea, leé todos con
  `listJiraIssueComments` (`orderBy: "created"`). De ahí salen tres cosas: la
  fecha de corte (el último comentario), lo que ya se dijo (para no
  repetirlo) y la forma del usuario (aperturas, largo, vocabulario, cómo
  nombra ambientes y personas).
- Si un comentario de hoy ya cubre parte del día, el nuevo cuenta solo lo
  posterior, sin referirse al anterior.

## 2. Reconstruir lo que pasó, día por día

Para cada tarea, recorré todo lo ocurrido entre la fecha de corte y hoy:

- **Commits** de todos los autores, no solo del usuario: `git log --all
  --since=<corte>` en el repo de la tarea y en los repos relacionados
  (contratos, librerías, pipelines). Lo que hace un compañero o el equipo de
  DevOps también es avance de la tarea.
- **MR**: si no hay CLI del servidor git, `git ls-remote origin
  'refs/merge-requests/*/head'` y comparar con la punta de cada rama.
- **Cambios sin commitear**: `git status` en el repo. Si las sesiones dicen
  que algo se aplicó pero no está en el remoto, mirá la copia local antes de
  darlo por no hecho.
- **Sesiones de trabajo** (`~/.claude/projects/<carpeta-del-repo>/*.jsonl`):
  filtrá por el `timestamp` de cada mensaje, no por la fecha del archivo, y
  convertí de UTC a la hora local. Leé los mensajes del usuario de cada día:
  ahí aparecen los chats, correos y respuestas de terceros que pega, las
  reuniones que menciona y las decisiones que toma. Los informes finales del
  asistente sirven para confirmar resultados de pruebas.
- **Correo y chats**, si hay un conector con sesión. Si no tiene sesión,
  decilo una vez y seguí con el resto.

Armá para cada tarea una lista de hechos con día y fuente antes de redactar.
Las reuniones largas, las revisiones con otros equipos y los pedidos enviados
son avance aunque no dejen commits.

Un sub agente puede recorrer las sesiones para ahorrar contexto, pero su
resumen no es la fuente. Antes de escribir, verificá cada dato que va al
comentario en el mensaje del usuario o el commit original.

## 3. Separar lo confirmado de lo que llegó de segunda mano

- Lo que un tercero dice que hizo otra persona ("X ya dio el ok", "Y le pasa
  el pedido a Z") no se escribe como hecho confirmado. Se describe como en
  curso: "el pedido se está gestionando a través de X".
- Un resultado de prueba va solo si la fuente lo dice ("los 7 casos pasan",
  "respondió 200"). Si no, se pregunta.
- Lo que solo existe en un plan o en una nota (fechas futuras, etapas) no se
  presenta como decidido salvo que el usuario lo haya confirmado.

## 4. Redactar

- **Un comentario por tarea** que sintetiza el período, con un párrafo por
  frente. El día va entre paréntesis solo en los hitos ("El jueves (17/12)
  se…"). Un comentario por día solo si el usuario lo pide.
- **Aperturas del usuario**: "Durante la semana…", "El día de hoy…", "El
  miércoles (16/12)…". Nunca frases de enlace con otro comentario ("Luego
  del comentario anterior", "Como se mencionó", "Más allá de esto").
- **Reuniones**: se nombra con quién y para qué ("nos reunimos con X para
  revisar…"), sin la duración ni el horario.
- **Personas**: el nombre tal como lo escribe el usuario; si escribió un
  apodo, se usa el apodo.
- **Ambientes**: con el nombre que el usuario usa en esa tarea o en su última
  corrección. Si corrigió un término, se respeta en adelante.
- **Sin detalles que no le importan al lector**: cantidad de ramas o de MR,
  números de commit, horas, problemas laterales de otro ambiente que no son
  el tema de la tarea.
- **Tareas bloqueadas con avance**: primero el avance, después en un párrafo
  aparte que la tarea sigue bloqueada, por qué y hasta cuándo.
- **Lo que ya se dijo** en un comentario anterior no se repite, aunque se
  haya renombrado (por ejemplo, una clave de servicio que pasó a llamarse de
  otra forma).

## 5. Preguntar y entregar

- No preguntes lo que las herramientas pueden verificar (si una MR existe,
  si una rama se pusheó, si un cambio está en develop).
- Preguntá, en no más de tres preguntas, solo lo que no está en ninguna
  fuente: resultados sin registro, decisiones sin confirmar, tareas sin repo
  conocido.
- Junto al borrador, una lista corta con el origen de los datos sensibles
  (aprobaciones, resultados, fechas) para que el usuario los valide rápido.
- Si el título de una tarea tiene un prefijo de estado que ya no aplica
  (por ejemplo "BLOQUEADO -"), avisalo; no lo cambies sin pedido.
