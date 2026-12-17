---
name: email
version: 1.1.0
description: |
  Redacta correos de trabajo en español con una forma única para todos los proyectos:
  incidentes, estado y pedidos, respuestas, solicitudes de pase o aprobación, cierres
  y seguimientos de correos sin respuesta.
  Aplica las mismas reglas de tono, formato, largo y estructura siempre; lo único que
  cambia por proyecto (formato de asunto, quién ejecuta en producción, correos modelo)
  se lee de .vscode/docs/correos.md. Usar cada vez que el usuario pide escribir, responder
  o corregir un correo.
trigger: /email
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash
  - Write
---

# email

Escribe correos que se mandan tal cual en la primera versión: asertivos, cortos, con la
causa antes que el efecto y un pedido concreto. La forma es siempre la misma; el proyecto
solo aporta datos.

## Uso

`/email <qué hay que escribir>` — puede incluir el hilo pegado, el correo a responder, un
mensaje que el usuario ya escribió para su equipo, un análisis o archivos de evidencia.

## Paso 1 — Contexto del proyecto

Leer `.vscode/docs/correos.md` del repo si existe. Aporta solo lo propio del proyecto:
formato del asunto, quién ejecuta las acciones en ambientes que no controlamos, cómo
presentar cada componente al cliente, correos modelo y dónde están los datos de referencia
verificados. Si contradice una regla de forma de este skill, gana este skill y se avisa.

Si el usuario ya escribió la situación en otro lado (mensaje al equipo, borrador), tomar
de ahí los hechos y las frases clave ("El problema es que...", "Como primera medida..."),
subir el registro, sacar lo informal y los detalles internos, y condensar.

## Paso 2 — Tipo de correo

Elegir uno y leer su referencia:

| Tipo | Cuándo | Referencia |
|---|---|---|
| Incidente | Algo falla o se comporta mal y hay que informar y pedir una acción | `reference/tipo-incidente.md` |
| Estado, plan y pedidos | Informar avance de uno o más frentes, plazos y lo que falta de otros | `reference/tipo-estado-y-pedidos.md` |
| Solicitud de pase o aprobación | Pedir pase a QA o producción, o aprobación de un cambio | `reference/tipo-solicitud.md` |
| Respuesta | Contestar una pregunta, adoptar una recomendación, proponer una reunión, cerrar un tema | `reference/tipo-respuesta.md` |
| Seguimiento | Insistir en el mismo hilo con un correo que no tuvo respuesta | ninguna, ver abajo |

Seguimiento: `Asunto: RE: <asunto anterior>`, el saludo del Paso 3 con los nombres ("Buenos días, <nombres>,"), "Les escribo para hacer seguimiento del correo anterior. Quedo atento a su respuesta." y firma. No repetir el pedido, no mencionar bloqueos, no hacer preguntas ni poner plazos, porque el correo anterior ya está en el hilo. Única excepción a la primera persona plural y al cierre fijo.

## Paso 3 — Reglas de forma (siempre)

Formato:
- Primera línea `Asunto: ...` (formato del proyecto si lo define). Si hay destinatarios conocidos, una línea `Para: ...` antes.
- Cero líneas en blanco en el cuerpo: asunto, saludo, párrafos, listas, cierre y firma en líneas consecutivas.
- Sin markdown: nada de negritas, cursivas ni backticks. Nombres técnicos (campos, endpoints, headers, rutas) en texto plano. Las listas con guion sí.
- Saludo: "Buenos días," o "Buenas tardes,". Nunca "Estimados:".
- Cierre fijo: "Quedo a disposición ante cualquier consulta. Saludos," y en la línea siguiente el nombre del usuario (de la memoria o de `git config user.name`).
- Datos de referencia (archivos, carpetas, cuentas, ramas, commits, MR, IDs) al final, después de la firma, bajo una línea "Datos de referencia".

Voz y tono:
- Primera persona plural, hablando por el equipo: "notamos", "les solicitamos", "ya estamos trabajando en". Singular solo para una oferta personal ("puedo estar disponible el martes").
- Asertivo y al grano: en pocas oraciones qué pasa, por qué y qué afecta; después directo al pedido o a la solución. Sin relato de la investigación; cómo se encontró, a lo sumo en una cláusula.
- Causa antes que efecto. El riesgo operativo real va después de explicar la causa, nunca en la primera línea.
- Cuantificar todo límite: "pueden quedar frenadas hasta 30 minutos", "cada 10 minutos", nunca "mientras dure" ni "varios".
- Lo inferido no se dice como hecho: "parecen", "por sus nombres, parecen..." y aclarar que se desconoce.
- Nunca nombrar a un sospechoso de un error o acción manual: "puede que otro servicio o alguien lo haya hecho manualmente".
- Sin oraciones que solo tranquilizan. "Sin impacto" entra en una cláusula ("así que no hay impacto en los cobros").
- No plantear preocupaciones que el equipo del cliente ya da por normales. El impacto se cuenta como lo que realmente duele: recursos desperdiciados, procesos frenados, demoras.
- El lector se entera por primera vez: presentar cada componente en su primera mención ("el servicio de conciliación, el proceso que cruza los pagos del día con el banco"). Sin jerga interna.
- Impacto observable con el mínimo detalle técnico; omitir componentes internos o partes no relacionadas que generen alarma.
- Trabajo ya en curso: "ya estamos trabajando en...", nunca "proponemos". "El objetivo es...", nunca "La idea...". "Para lograrlo, proponemos...", nunca "Como enfoque...".
- Nunca asumir que nuestro equipo ejecuta acciones en ambientes que no controla (producción, DMZ, cuentas del cliente): se les solicita a quienes corresponde y se ofrece una llamada para guiar.
- Tono proactivo: seguimos trabajando y pedimos ahora lo que falta; nunca traspasar el problema y esperar.
- Dejar afuera lo descartado y lo que no ayuda a actuar.

Largo:
- Un párrafo por idea, de una a tres oraciones. Viñetas solo para acciones, cambios o pedidos concretos.
- Un incidente completo entra en unas 300 palabras de cuerpo, sin contar los datos de referencia. Una respuesta, en tres o cuatro líneas.

## Paso 4 — Revisión antes de entregar

Releer el borrador contra esta lista y corregir sin preguntar. Un Seguimiento solo se revisa contra el primer ítem y contra su texto fijo del Paso 2:

- [ ] Cero líneas en blanco y cero markdown.
- [ ] La primera oración no es el efecto ni el riesgo.
- [ ] Ninguna suposición escrita como hecho; ningún sospechoso nombrado.
- [ ] Todo límite y plazo cuantificado, toda etapa con fecha o duración.
- [ ] Cada componente presentado en su primera mención.
- [ ] Cada pedido dirigido a alguien concreto, con plazo.
- [ ] Ningún "proponemos" sobre trabajo en curso, ningún "La idea", ningún "Estimados".
- [ ] Datos de referencia solo de un correo enviado o fuente verificada; nunca números de tarjeta, tokens ni secretos.
- [ ] Más corto que el modelo del tipo; si no, recortar.

## Paso 5 — Entrega

Guardar en `.vscode/temporary/correos/<YYYY-MM-DD>-<slug>.md` (crear la carpeta) y mostrar
el correo completo. Debajo, fuera del correo, una línea con los datos que no se pudieron
verificar, si los hay. Nunca enviar ni publicar nada.
