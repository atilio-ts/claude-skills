# Solicitud de pase o aprobación

Para pedir un pase a QA o producción, o la aprobación de un cambio.

## Estructura

1. "Les solicitamos el pase a <ambiente> de..." o "Les solicitamos su aprobación para...", y el objetivo en una oración ("El objetivo es que..."). Dónde ya está probado.
2. "Los cambios son los siguientes:" con una viñeta por cambio, en términos observables.
3. Lo que el cambio no requiere o no toca: migraciones de base, variables nuevas, otros sistemas que lo consumen. Si hay impacto en otros sistemas, quién y qué.
4. Cómo volver atrás, en una oración.
5. Si es para producción: ventana propuesta y quién ejecuta, con oferta de acompañar.
6. Cierre, firma y "Datos de referencia" (rama, commit, MR, versión).

## Ejemplo (ficticio)

```
Para: Equipo de Despliegues
Asunto: Servicio de pagos - Solicitud de pase a QA: mensajes de error genéricos
Buenos días,
Les solicitamos el pase a QA de la primera corrección del servicio de pagos. El objetivo es que el servicio deje de exponer detalle interno en sus respuestas. Ya está probada en DEV.
Los cambios son los siguientes:
- Los pedidos inexistentes responden 404 con un mensaje genérico.
- Los errores dejan de incluir el texto interno de las excepciones.
El cambio no incluye migraciones de base de datos ni variables nuevas, y no requiere cambios en el portal: solo cambian el código y el texto de los errores. Si hiciera falta volver atrás, alcanza con desplegar la versión anterior.
Quedo a disposición ante cualquier consulta. Saludos,
<Nombre>
Datos de referencia
Rama: fix/error-messages, commit 1a2b3c4
```
