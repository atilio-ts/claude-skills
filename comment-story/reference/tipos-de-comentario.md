# Tipos de comentario

Elegí el tipo según lo que el usuario contó. Todos siguen las reglas de
`tono-y-estilo.md`: párrafos, un frente por párrafo, la voz de la tarea y
sin identificadores de código.

## Pase de ambiente o inicio de pruebas

Una o dos oraciones: qué ambiente, qué se hizo y que se iniciaron las pruebas.
Si viene de un ambiente anterior, mencionar cómo salió.

> Luego de las pruebas exitosas en el ambiente DEV, el día de hoy se hizo el
> pase al ambiente QA y se iniciaron las pruebas.

> El día de ayer se aprobaron los cambios y se realizó el pase al ambiente DEV.
> Se estarán realizando las pruebas correspondientes antes de pedir el pase a
> QA.

## Resultado de pruebas

Primero el resultado general, después qué se cubrió y, al final, hallazgos y
estado. Sin viñetas: lo cubierto se enumera dentro de la oración.

> Durante la semana se completaron las pruebas en QA del cambio, sin fallas.
> Se verificaron la descarga de archivos nuevos y la de archivos que ya
> existían en la carpeta de destino, y en todos los casos se obtuvo el
> resultado esperado.
>
> Quedo atento al pase a los siguientes ambientes.

Si se encontró algo, se explica por su efecto y se indica el estado: "Se
detectó un problema de visualización menor en la pantalla de lotes anteriores
a los cambios, ya corregido y en revisión."

## Avance de trabajo

Qué problema se atendió, por qué importa y qué se hizo, en uno a tres
párrafos. La causa se cuenta por su efecto, y los cambios por lo que logran.

> Esta semana se trabajó en los lotes que quedaban sin terminar al procesar
> la respuesta del servicio de actualización de tarjetas. Ocurría cuando un
> comercio subía dos veces el mismo archivo y ambos lotes se bloqueaban entre
> sí.
>
> Se corrigió para que ese conflicto no frene el procesamiento y quede
> registrado para su seguimiento, y se agregaron pruebas automáticas que
> reproducen el caso.

## Revisión con herramienta de calidad

Qué se revisó, qué tipos de correcciones se aplicaron y quién debe comentar.
Los tipos de corrección se enumeran dentro de la oración, sin detalle técnico.

> El día de ayer se realizó una revisión con Sonar de la implementación
> inicial. Se aplicaron correcciones en el manejo de fechas, el recorrido de
> listas y la definición de excepciones. Quedo atento a los comentarios del
> equipo de revisión.

## Code review o MR compartida

Qué se pidió en la revisión, qué se corrigió y que se compartió la MR. La MR
va en una línea aparte, al final, solo si el usuario la pasó.

> El día de hoy se hizo la code review, en la cual se pidió bajar el nivel de
> detalle de los registros de los servicios que envían mensajes al Core. Ya se
> corrigió lo solicitado y se compartió la MR con el equipo. Quedo atento.

## Reunión o coordinación con el cliente

Qué se logró o se acordó y qué sigue; la reunión en sí no es la noticia. Se
nombra a la persona con la que se trabajó solo si el usuario la menciona.

> El día de hoy, en una reunión con el equipo de infraestructura, se ejecutó
> con éxito el pipeline y se levantó el servicio con la configuración
> descargada desde su repositorio. Se probó la consulta de destinatarios y el
> servicio respondió correctamente, informando que no pudo llegar a la cola de
> mensajes, lo que parece ser un tema de ruteo.

> El día de hoy se mantuvo una reunión con el cliente para aclarar el alcance
> del cambio en la pantalla de lotes. Se acordó priorizar la corrección de los
> filtros y dejar los ajustes visuales para una siguiente etapa. Quedo atento a
> la confirmación del cliente para continuar.

## Bloqueo, decisión o cambio de prioridad

Qué pasó, qué se decidió y qué queda en espera.

> Se coordinó con infraestructura la actualización del entorno de despliegue
> para estos proyectos. Debido al esfuerzo que implica y a la prioridad que
> hoy tiene otra modernización, se decidió pausar esta tarea y retomarla más
> adelante. Quedamos atentos a novedades para continuar.

Si la decisión acota o posterga parte del alcance, se dice qué se posterga y
por qué en una oración, sin enumerar lo descartado.

## Seguimiento de una tarea bloqueada

Una o dos oraciones: la novedad sobre lo que bloquea y la condición para
destrabar. Si la misma novedad afecta a varias tareas, va el mismo texto en
cada una.

> Durante la semana el equipo de infraestructura confirmó que el ruteo hacia
> la cola de mensajes ya se encuentra en proceso, y avisará cuando esté listo.
> La tarea sigue bloqueada hasta contar con ese cambio.

## Plan del día

Una oración con lo que se va a hacer hoy, cuando el usuario quiere dejarlo
registrado antes de hacerlo.

> El día de hoy se analizará en detalle la validación del token del usuario
> en el servicio y se enviará un correo explicativo al respecto.

## Análisis o evaluación con referencias

Qué se evaluó, qué opción quedó como recomendada y por qué, en uno o dos
párrafos. Las referencias que lo sostienen (licencias, documentación,
versiones) van al final como lista corta con su link.

> El día de ayer se evaluaron las opciones para conectar la nueva librería
> con la cola de mensajes. La opción más fuerte por el momento es el cliente
> oficial del proveedor, el mismo que ya usa la versión anterior, porque las
> demás requieren cambios en el servidor.
>
> Licencias de cada librería:
>
> - Versión anterior: <link>
> - Versión nueva: <link>

## Cierre o espera de producción

Qué quedó terminado y qué falta para producción. Si el pase a producción es
incierto, indicar que se cierra la tarea y que se abrirá otra para su
seguimiento. Cuando el pase ya se hizo, se dice qué cambia desde ahora y se
cierra con "por lo que se da la tarea por terminada". Si las pruebas en QA
destraban algo que bloqueaba la tarea (ruteo, pipeline, configuración), se
dice que con eso queda confirmado que ya funciona.

> Ayer se realizó el pase a los ambientes de DEV y QA de los endpoints de
> orders y payments, y las pruebas funcionaron correctamente. Con esto
> confirmamos que el ruteo y el pipeline nuevo ya funcionan en QA. Damos por
> cerrada la tarea y abriremos otra
> para el pase a producción y su seguimiento cuando sea oportuno.

> El día de hoy se realizó el pase a producción de la versión 2.3.0, que
> incluye esta corrección. A partir de ahora el servicio ya no vuelve a enviar
> un archivo viejo cuando en el destino existe uno con el mismo nombre, por lo
> que se da la tarea por terminada.

> El día de hoy se hizo la code review de las últimas correcciones, que ya
> fueron aprobadas, y luego se aprobó el pase a QA. Como es incierto cuándo se
> realizará el pase a producción, se da la tarea por terminada y se abrirá otra
> para ese seguimiento.

## Avance de varios días

Por defecto, un solo texto que sintetiza el período ("Durante la semana…"),
con un párrafo por frente y el día entre paréntesis solo en los hitos ("El
jueves (17/12) se…"). Si el usuario pide un texto por día, cada uno lleva su
apertura ("El día de ayer…", "El día de hoy…"), el día en curso retoma con
"se continuó con…" lo que ya se había iniciado, y la revisión de código va en
un segundo párrafo.

> Durante la semana se implementaron en la librería el envío y la recepción
> de mensajes, y como no contamos con acceso a una cola real se armó una cola
> local con un servicio simulado, donde las pruebas dieron el resultado
> esperado.
>
> El jueves (17/12) se repasó con el equipo la code review de la librería, se
> aplicaron sus correcciones y se actualizó la versión de la plataforma. La
> prueba en homologación queda pendiente hasta contar con acceso a la cola.

Ejemplo de un texto por día, solo si el usuario lo pide:

> El día de hoy se continuó con la separación y delimitación de las capas de
> aplicación e infraestructura, asegurando que cada una se limite a sus
> responsabilidades. Se unificó el registro de las solicitudes en un único
> componente y se centralizaron los nombres de los datos de cabecera.
>
> También se realizó una revisión de código de la capa de acceso, se
> corrigieron los puntos observados y se verificó que el proyecto compile y
> que las pruebas automáticas pasen. Quedo atento a los comentarios de la code
> review.

## Combinar tipos

Si una misma novedad abarca dos tipos, un solo texto corto con el orden más
natural: primero lo que pasó (pruebas o pase) y al final el estado o la espera.
Ejemplo: resultado de pruebas más espera de producción termina con "Quedo
atento al pase a producción".

Si son novedades independientes de la misma tarea (un avance y un pedido a
otro equipo), cada una va en su propio párrafo. Si se registraron en
momentos distintos, conviene un comentario por novedad.
