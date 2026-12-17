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

## Variante: a los jefes del cliente cuando un plazo se corre

Cuando el estado va a los responsables del cliente y el plazo comprometido ya no se cumple tal como se propuso:

- Responder en el hilo donde se fijaron los plazos, no en un hilo nuevo.
- Definir en una cláusula cada modo o etapa la primera vez que aparece ("en modo log: el servicio valida cada solicitud y registra las que rechazaría, sin bloquear el acceso"). Nombrar el componente que hace cada cosa: el login lo hace el portal, el servicio valida el token de cada solicitud.
- Lo que falló, en una frase técnica pero simple ("no tiene habilitada la salida de red hacia X"), sin nombres internos de infraestructura (gateways, subredes, IDs). Seguido de por qué esa pieza importa para el objetivo.
- La solución elegida y el pedido ya hecho con su fecha. Repetir el pedido en la viñeta del responsable está bien: se lee por separado.
- Fechas: nunca "no vamos a poder cumplir". Decir que las fechas suponían un escenario sin contratiempos, nombrar el contratiempo y dar el plazo del cliente como alcanzable si los pendientes se resuelven antes de un día concreto.
- El riesgo mientras tanto: explicar por qué el sistema hoy no se protege solo y qué pasaría si la capa anterior fuera vulnerada. No sugerir que otra capa ya cubre el riesgo si el hallazgo dice lo contrario.
- Pedido al jefe: "evaluar la solicitud de una excepción" (al congelamiento, al proceso), con sub-ítems que digan qué cambio, quién lo ejecuta y en qué ambientes. No asumir que conoce los nombres internos: en vez de listar cambios sin explicar, referirse a "los cambios mencionados en este correo".
- Pedidos de datos de prueba: decir qué falta y por qué ("los que tenemos hasta el momento son de tipo X") y para qué sirve cada uno.
- Cierre de próximos pasos en futuro y registro formal ("solicitaremos", "posteriormente activaremos", "prevemos pasar"), nunca de tú a tú ("pasamos", "terminamos"). Mencionar el trabajo en paralelo que ya está en desarrollo, en una frase.
- Usar el nombre de ambiente del cliente (por ejemplo "homologación" y no "QA"), según el `correos.md` del proyecto.
