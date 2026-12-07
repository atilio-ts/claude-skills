# Estado, plan y pedidos

Para informar el avance de uno o más frentes, sus plazos, y pedir ya lo que falta de otros.

## Estructura

1. Apertura: agradecer al remitente por nombre en una cláusula, decir de qué sistema y de qué punto de su plan se informa, y adelantar toda restricción de fechas (feriados, congelamientos).
2. "Estamos trabajando en N frentes:" y un bloque por frente: título corto en texto plano terminado en punto, y un párrafo con qué cambia para el cliente en términos observables, el estado actual y el próximo paso con fecha ("mañana 4/12 solicitamos el pase a QA").
3. Si un frente depende de datos que no controlamos: primero lo que verificamos nosotros y con qué; después lo que falta; después las opciones en viñetas, nuestra propuesta con por qué es más barata y la alternativa con lo que requeriría. Cerrar con cuál proponemos.
4. Entregas por etapas en viñetas, cada una con fechas o duraciones concretas ("tres días de desarrollo y dos de pruebas, a continuación de la etapa 1"). Nunca abiertas.
5. "Para no frenar el avance, necesitamos confirmar desde ya:" con una viñeta por persona o equipo, dirigida por nombre, como pregunta o acción concreta con plazo.
6. Antes del cierre: una línea que anuncia un correo posterior con el detalle y su fecha, y a lo sumo una línea sobre una mejora futura.
7. Cierre y firma.

Datos técnicos (campos, endpoints, headers) nombrados con precisión y explicados en pocas palabras cada uno.

## Ejemplo (ficticio, abreviado)

```
Asunto: RE: Plan de mejoras del portal - Estado del punto 4
Buenas tardes,
Gracias, Laura, por el resumen. Les compartimos el estado y los plazos del servicio de pagos, punto 4. Tengan en cuenta que el lunes 15 es feriado.
Estamos trabajando en dos frentes:
Mensajes de error. Los endpoints dejan de devolver detalle interno y responden 404 para pedidos inexistentes. Ya está en pruebas en DEV; mañana 10/5 solicitamos el pase a QA.
Validación del usuario. Revisamos un token JWT del portal en QA: trae el usuario y su rol, pero no los comercios que puede operar. Los podemos obtener de dos formas:
- Desde el backend del portal, con el mismo token del usuario. No requiere credenciales nuevas.
- Desde el servicio de comercios, que requiere credenciales y acceso de red.
Proponemos la primera.
Para no frenar el avance, necesitamos confirmar desde ya:
- Diego: ¿el portal puede enviar el token en cada llamada, en el header Authorization? Idealmente antes del 12/5.
- Infraestructura: habilitar la salida HTTPS hacia el portal en DEV y QA antes del 14/5.
Mañana les enviamos un correo aparte con el detalle de la implementación.
Quedo a disposición ante cualquier consulta. Saludos,
<Nombre>
```
