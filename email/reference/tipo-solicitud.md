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

## Pedido a un responsable

Cuando se pide una autorización o una gestión a un jefe o responsable del cliente (por ejemplo, una excepción durante un freeze), sea por correo o por chat. Registro formal pero corto. No agregar secciones extra (rollback, producción, detalle de pase) salvo que el usuario las pida.

Por chat es un mensaje, no un correo: va tal como el ejemplo, sin asunto ni firma. Por correo se mantiene el cuerpo (pasos 2 a 5), pero el asunto, el saludo y el cierre siguen las reglas fijas del Paso 3 del SKILL.md, en lugar de los pasos 1 y 6.

1. Saludo con el nombre: "<Nombre>, ¿cómo estás?".
2. Para qué: "Sobre la corrección <X>: queremos incorporar ..., de manera de ..., evitando así ...". El beneficio en términos de negocio, sin detalle técnico.
3. Qué se necesita y con quién se viene coordinando.
4. Por qué hace falta su intervención: quién autoriza y por qué (período de freeze, aprobación de otra área).
5. "Detalle del cambio requerido:" con una línea `Campo: valor` por dato (origen, cuenta, red, destino, operaciones).
6. Cierre corto de agradecimiento.

Ejemplo (ficticio):

```
Laura, ¿cómo estás?
Sobre la corrección 2 de la auditoría: queremos que el servicio de pagos verifique el usuario autenticado en el portal, de manera de garantizar que cada comercio solo opere sobre sus propios datos, evitando así el acceso a información de otros comercios.
Para continuar con las pruebas en homologación necesitamos habilitar la comunicación entre el servicio de pagos y el API de comercios por la red interna, como venimos coordinando con Infraestructura.
Como estamos en período de freeze, necesitamos contar con la autorización de Seguridad.
Detalle del cambio requerido:
- Origen: servicio de pagos de homologación, red 10.0.0.0/24.
- Destino: API de comercios de homologación, por la red interna.
- Operaciones: exclusivamente consultas de lectura.
Muchas gracias.
```
