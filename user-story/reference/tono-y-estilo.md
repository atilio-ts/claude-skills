# Tono y estilo

## Quién lee esto

Scrum Masters y otras personas del equipo que no necesariamente tienen
conocimiento técnico profundo. Lo que les importa es entender **qué cambia y
por qué es necesario**, no el mecanismo interno paso a paso. Está bien
mencionar archivos, clases, nombres de servicios o fragmentos de código —
son identificadores necesarios para que un desarrollador pueda ubicar el
cambio — pero cada mención técnica relevante tiene que venir acompañada de
una traducción a impacto, en una frase, para quien no lee código.

Ejemplo de la traducción que hay que hacer siempre:

> Solo lo técnico: "credentialUpdate se sobrescribe entre el driver del actualizador y
> el del procesador."

> Con impacto agregado: "El campo que indica si la tarjeta fue actualizada
> se pisa entre dos pasos del proceso, lo que hace que el comercio no reciba
> el aviso de la actualización aunque el sistema sí tenga la tarjeta nueva."

Ver `tipo-bugfix.md` para el ejemplo completo antes/después de un caso real.

## Reglas de redacción

- **Idioma**: español, a menos que el usuario indique lo contrario.
- **Tono**: natural y directo, como lo escribiría un integrante del equipo,
  no un documento corporativo. Usar primera persona del plural cuando
  corresponda ("se nos compartieron los documentos", "nos indicaron que",
  "tenemos el requerimiento de"). Evitar frases como "cabe destacar que",
  "en el marco de", "a los efectos de", y etiquetas que suenan robóticas
  ("Investigación:", "Causa:", "La idea es", "El enfoque es"): usar "El
  objetivo de esta tarea es …" y "Para lograrlo, proponemos …".
- **Asertivo y al grano.** El problema se plantea en pocas oraciones: qué
  pasa, por qué y qué afecta, con la causa antes del efecto ("El problema es
  que …"). Después se va directo a la tarea. Cómo se encontró el problema
  ocupa como mucho una cláusula; nada de relato de la investigación ni de
  contexto que quien lee no necesita para actuar.
- **Impacto exacto y cuantificado.** Decir lo que realmente pasa ("las
  transferencias demoran hasta 30 minutos", no "se frenan" si no se frenan) y
  cuantificar los límites en lugar de dejarlos abiertos ("mientras dure").
  El riesgo real va después de explicar la causa, nunca en la primera línea.
- **Sin suposiciones.** No afirmar orígenes, dueños ni causas sin confirmar:
  "parecen ser de otro proceso, aunque no sabemos cómo llegaron", o
  directamente "archivos que no pertenecen a <SISTEMA>".
- **Sin oraciones que solo tranquilizan.** "No hay impacto en los cobros"
  cabe en una cláusula; no se agregan párrafos que explican por qué algo no
  es grave. Tampoco se cuenta lo que se descartó.
- **Personas**: no nombrar compañeros ni personas en historias y bugs; hablar
  de equipos ("el equipo de infraestructura", "el equipo responsable"). La
  excepción son las minutas de reunión (`tipo-reunion.md`). Nunca señalar a
  alguien por un error o una acción manual: "puede que otro servicio o
  alguien lo haya hecho manualmente".
- **Contexto**: describir de dónde viene la tarea en términos concretos —
  qué se recibió, quién lo solicitó, qué documento o evento lo desencadenó.
  Evitar aperturas impersonales tipo "El documento X introduce Y"; preferir
  "Se nos compartió el documento X, en el cual se menciona Y".
- **Vocabulario técnico**: los nombres de código, clases, servicios, rutas o
  campos técnicos se mantienen en su formato original — son identificadores,
  no prosa. No hay que "traducirlos" ni sacarlos, solo explicar qué significan
  para el negocio cuando sea relevante.
- **Longitud**: lo suficientemente detallado para que un tercero entienda el
  alcance, sin repetir información ni agregar relleno. Ante la duda, más
  corto: nadie lee una tarea larguísima. Si el trabajo de otra historia es
  contexto, se enlaza por su clave en vez de contarlo de nuevo.
- **Sin saltos de línea manuales dentro de un párrafo**: nunca cortes una
  oración con un salto de línea para que se vea prolija en el archivo o en
  el editor. Tanto Asana como Jira reformatean el texto dinámicamente según
  el ancho de pantalla del que lo lee, así que un corte manual mitad de
  oración termina en un renglón suelto y mal cortado dentro de la app. Cada
  párrafo es una única línea continua; el salto de línea se usa solo entre
  párrafos, secciones o ítems de una lista.
- **Viñetas**: usar listas cuando hay más de dos elementos enumerables.
  Evitar párrafos densos con enumeraciones en prosa.

## No asumas que es un bug

Antes de redactar una historia de tipo bug fix, seguí el paso obligatorio de
`tipo-bugfix.md`: preguntale al usuario si el comportamiento fue siempre un
error, o si es una funcionalidad que se diseñó de una manera y el proyecto
evolucionó hasta dejar ese diseño desactualizado. La redacción cambia según
la respuesta — no es lo mismo un error de implementación que una limitación
de un diseño que en su momento fue válido.

## Checklist rápido antes de entregar

- ¿Cada mención técnica importante tiene su frase de impacto al lado?
- ¿Se evitó el lenguaje acusatorio o de reporte formal de incidente?
- ¿Un Scrum Master que no programa podría explicarle a un stakeholder qué
  cambió y por qué, solo leyendo esto?
- ¿Cada párrafo del resultado final va en una sola línea continua, sin
  saltos de línea manuales a mitad de oración?
- ¿Se lee como una tarea a hacer y no como un registro de lo hecho?
- ¿Quedó algún nombre de persona, dato de una corrida puntual (ids, conteos)
  o etiqueta robótica ("Investigación:", "la idea", "enfoque")?
- ¿El contexto va directo al problema, sin relato de cómo se encontró ni
  oraciones que solo tranquilizan?
- ¿El impacto es exacto, los límites están cuantificados y no se afirma
  ningún origen o causa sin confirmar?
