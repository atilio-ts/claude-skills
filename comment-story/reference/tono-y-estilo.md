# Tono y estilo

## Quién lee esto

Scrum Masters y otras personas del equipo que no necesariamente leen código.
Lo que les importa es saber qué se hizo, en qué estado quedó y qué se espera
a continuación. Un comentario de Jira es un registro de avance, no un informe
técnico.

## Reglas de redacción

- **Idioma**: español, con tildes y ñ.
- **Párrafos, no viñetas.** El comentario se escribe en párrafos breves que
  resumen lo hecho. Solo se usan viñetas si el usuario las pide
  explícitamente. Si hay varios elementos, se enumeran dentro de la oración
  ("las pruebas cubrieron A, B y C").
- **Voz.** Impersonal en pasado ("se realizó el pase", "se completaron las
  pruebas") o primera persona del plural ("enviamos un correo", "compartimos
  los cambios", "quedamos a la espera"). Se sigue la voz de los comentarios
  anteriores de la misma tarea; el plural es habitual cuando la tarea
  involucra correos o pedidos al cliente o a otros equipos.
- **Un frente por párrafo.** Temas distintos (un pedido de infraestructura,
  una prueba, un cambio en otro componente) van en párrafos separados, nunca
  encadenados en una misma oración con comas. Si un tema no tiene relación
  con la tarea, no va en ese comentario.
- **Resultados, no actividades.** De una reunión o una prueba se cuenta qué
  se logró o se decidió ("se ejecutó con éxito el pipeline y se levantó el
  servicio"), no que ocurrió ("se mantuvo una reunión para revisar los
  avances").
- **Apertura natural.** Según el caso: "El día de hoy se…", "El día de ayer
  se…", "Durante la semana se…", "El martes (1/12) se…", "Luego de las
  pruebas en DEV se…". No variar por variar: son las aperturas habituales del
  equipo.
- **Cierre opcional.** Cuando el usuario lo indica o el estado lo pide, la
  última oración dice qué se espera. Cierres habituales: "Quedo atento a los
  resultados", "Quedamos a la espera de su confirmación para realizar el
  pase", "La tarea sigue bloqueada hasta contar con …", "…por lo que se da la
  tarea por terminada". Es el único lugar donde se admite la primera persona
  singular. Si no hay nada que esperar, el comentario termina con el último
  hecho.
- **Precisión en el impacto.** Decir exactamente qué pasa: si algo demora,
  "demora"; no "se frena" si no se frena. Los límites se cuantifican
  ("hasta 30 minutos", "cada 10 minutos").
- **Sin suposiciones.** No afirmar orígenes, dueños ni causas que el equipo
  no confirmó. Lo inferido se escribe con "parece" o se deja fuera.
- **Resultado explícito.** Decir cómo salió: "sin fallas", "con el resultado
  esperado", "ya corregido y en revisión". Si algo falló, decirlo con su
  impacto y su estado.
- **Largo.** Pase de ambiente, bloqueo o cierre: una o dos oraciones. Avance
  o resultado de pruebas: uno a tres párrafos cortos, de 40 a 80 palabras
  cada uno. Sin repetir información ni agregar relleno. Un avance se resume
  en qué se hizo y para qué sirve, no en la lista de piezas tocadas.
- **Links.** La MR va en una línea: "Comparto la MR para verificación:
  <link>". Una tarea relacionada se nombra por su clave. Las referencias que
  sostienen un análisis (licencias, documentación, versiones) van al final
  como lista corta: es el único caso en que se usan viñetas.
- **Un párrafo es una única línea continua.** No cortar oraciones con saltos
  de línea manuales: Jira reformatea el texto según el ancho de pantalla. El
  salto de línea se usa solo entre párrafos.
- **Sin formato.** Sin negritas, sin encabezados, sin tablas y sin emojis.

## Nivel de lenguaje

- Se nombran sistemas, servicios, productos, herramientas, funcionalidades,
  procesos y ambientes por su nombre (el servicio de pagos, el bus de
  archivos, el pipeline en Jenkins, DEV, QA, producción, la pantalla de
  lotes). Un término técnico poco conocido que el usuario no usó se aclara
  entre paréntesis la primera vez.
- Lo que el usuario escribe en inglés queda en inglés, sin traducir ni
  aclarar, aunque sea poco conocido: nombres de servicios, endpoints y
  middlewares (orders, payments, el middleware accounts), "feature flag",
  "modo debug", "endpoints". Ante la duda, se usa la palabra
  exacta que usó el usuario o que ya aparece en sus comentarios.
- Nunca se nombran tablas, columnas, índices, clases, métodos, campos ni
  nombres de variables. Nada entre backticks. Pregunta de control: si el
  término solo existe dentro del código, no va.
- La causa se explica por su efecto funcional ("un archivo subido dos veces
  dejaba lotes sin terminar") y la solución por lo que logra ("evita que ese
  conflicto frene el procesamiento"), no por cómo está implementada.
- Se puede mencionar que se agregaron pruebas automáticas, sin detallarlas.
- Evitar jerga de desarrollo que el usuario no usó ("refactor", "deadlock",
  "query"): preferir "reorganización", "bloqueo entre procesos", "consulta".
- Se pueden incluir fechas ("el 10/11") y números de versión ("versión
  2.3.0") cuando aportan al seguimiento.
- Personas: se nombran cuando el usuario las menciona y su papel es
  confirmar, revisar, ayudar o resolver algo ("X confirmó que la
  infraestructura ya se encuentra en proceso", "se corrigió en base a los
  comentarios de X"). Nunca se nombra a alguien en relación con un error o
  una acción indebida: "puede que otro servicio o alguien lo haya hecho
  manualmente". Sin nombres de comercios ni identificadores de lotes. Un
  nombre que el usuario aceptó no se marca como error al revisar comentarios
  ya publicados; las faltas de ortografía se avisan aparte.
- Se pueden nombrar las herramientas de calidad del equipo (Sonar, la code
  review) y las capas de la arquitectura (aplicación, infraestructura, acceso)
  por su responsabilidad, sin nombrar clases ni módulos de código.
- Si el usuario da una frase o un ejemplo del texto que quiere, se conserva su
  redacción y se completa con el mismo tono; no se reescribe desde cero.

## Qué no incluir

- Nada que el usuario no haya contado: resultados, conclusiones, salvedades
  ni próximos pasos agregados por cuenta propia.
- Temas que el usuario pidió dejar fuera, ni caídas o problemas de sistemas
  de terceros que no sean el tema del comentario.
- La code review o la revisión de calidad, salvo que el usuario la mencione.
- Pasos del proceso de trabajo ni descripciones de cómo se probó,
  más allá de qué se cubrió.
- Justificaciones largas ni disculpas.
- Oraciones que solo tranquilizan y no informan ni piden nada. "No hay
  impacto" cabe en una cláusula corta.
- Lo que se descartó y no ayuda a quien lee a actuar.
- Menciones a herramientas de asistencia ni a la forma en que se redactó el
  comentario.

## Ejemplo antes y después

Antes (técnico, con viñetas):

> Se ejecutó la batería completa de pruebas (217 tests) y se cargaron 10 lotes
> por los tres formatos.
> - El campo `credentialUpdate` y el campo `tokenizationStatus` quedan
>   independientes.
> - Los endpoints de filtros devuelven `invalid.argument` ante un valor no
>   válido.

Después (párrafos, lenguaje llano):

> Durante la semana se completaron las pruebas en QA de la separación entre la
> actualización de tarjetas y la tokenización, sin fallas en los cambios. Se
> cargaron y siguieron hasta el final 10 lotes de prueba con los tres formatos
> y se ejecutaron los tests automáticos, confirmando que cada estado se informa
> por separado y que ninguna presentación queda sin estado.
>
> Se probaron además el archivo de resultado para el comercio, las
> devoluciones, los filtros de la API y la carga simultánea de lotes, sin
> bloqueos. Se detectó un problema de visualización menor en la pantalla de
> lotes anteriores a los cambios, ya corregido y en revisión.

## Checklist rápido antes de entregar

- ¿Es texto en párrafos, sin negritas ni encabezados, con viñetas solo para
  referencias al final?
- ¿Cada párrafo está en una sola línea continua y trata un solo frente?
- ¿Sigue la voz de los comentarios anteriores de la tarea, con la primera
  persona singular solo en el cierre?
- ¿Dice cómo salió y en qué estado quedó, sin "se mantuvo una reunión" vacío?
- ¿Se evitó todo identificador de código, backtick e ID, y cada persona
  nombrada aparece confirmando o ayudando, nunca ligada a un error?
- ¿El impacto es exacto y no afirma nada que el equipo no confirmó?
- ¿Un Scrum Master que no programa entendería qué se hizo y qué sigue?
- ¿Respeta tildes y ñ, y no repite lo que ya decía un comentario anterior?
- ¿Tiene un largo parecido a los últimos comentarios del usuario?
- ¿Todo lo que afirma lo contó el usuario o sale de las fuentes?
- ¿Cada comentario indica en qué tarea va y si es nuevo o reemplaza otro?
- ¿Abre como el usuario, sin frases de enlace con otro comentario ("Luego
  del comentario anterior", "Como se mencionó", "Más allá de esto")?
- ¿Las reuniones dicen con quién y para qué, sin duración ni horario?
- ¿Lo que llegó de segunda mano ("X dijo que Y aprobó") está escrito como en
  curso y no como hecho confirmado?
- ¿Los nombres de personas y ambientes están escritos como los escribe el
  usuario?
