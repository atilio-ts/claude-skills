# Guía de migración legacy → <proyecto>

Equivalencias, reglas y pasos para portar una feature de la API legacy a este proyecto.
Este archivo vive en `.vscode/docs/migration-guide.md` (fuera de git). Contexto general:
`.vscode/CLAUDE.md`. Las fichas de cada feature legacy las genera
`/legacy-analyze` en `.vscode/docs/legacy/<feature>.md`. El legacy es la fuente de verdad: headers,
`required`, códigos de error y orden.

Criterio de paridad: el moderno devuelve al cliente el mismo status HTTP y el mismo body que el
legacy y, si el backend es MQ/AS400, envía al core los mismos bytes. La estructura interna
(capas, nombres, clases) puede cambiar libremente.

Las secciones `Fuentes`, `Features`, `Precedentes`, `Reglas del dominio`, `Decisiones que no se reportan`, `Entrega`, `Revisión de seguridad` y `Validación de etapas` son obligatorias: las leen los skills y agentes del flujo. Si falta una, el
skill se detiene y nombra la que falta.

## Fuentes

Backend: `<mq-as400>`

Rutas relativas a la raíz del repo (clones locales usados solo como referencia de lectura):

| Qué | Ruta |
|---|---|
| API legacy (controllers, adapters, modelos HTTP) | `<ruta>` |
| Lógica legacy (services, comandos, clientes) | `<ruta>` |
| Configuración legacy | `<ruta>` |
| Librerías legacy | `<rutas>` |
| Librerías modernas y versiones | `<artefactos y versión; dónde se declaran>` |
| Plantilla de la que sale el proyecto | `<ruta>` |
| Clase base de los comandos MQ (`<CommandBase>` en los skills) | `<clase>` |
| Doble de test del ejecutor de comandos (`<fake executor>`) | `<clase>` |

Paquete raíz legacy: `<paquete>`. Paquete raíz moderno: `<paquete>`.

`Backend:` elige el `reference/` que cargan los skills. Hoy existe `mq-as400`. Con otro valor, los
skills piden confirmar el criterio de paridad antes de seguir.

## Features

| Feature | Endpoints legacy | Controller legacy | Services legacy | Ficha |
|---|---|---|---|---|
| `<feature>` | `<MÉTODO /ruta>` | `<clase>` | `<clases>` | `.vscode/docs/legacy/<feature>.md` |

## Precedentes

Qué clase ya migrada se copia para cada tipo de pieza. Cada fila es una forma que el proyecto ya
aprobó; ante una pieza nueva, se busca primero acá.

| Tipo de pieza | Precedente | Dónde |
|---|---|---|
| Endpoint de lectura | `<clase>` | `<ruta>` |
| Endpoint de escritura | `<clase>` | `<ruta>` |
| Comando del backend | `<clase>` | `<ruta>` |
| Cliente que no es del backend principal (REST, SOAP) | `<clase>` | `<ruta>` |

## Reglas del dominio

Reglas de negocio que la revisión de paridad verifica contra el legacy, con la cita
`archivo:línea` del legacy.

| Regla | Qué hace el legacy | Dónde se verifica |
|---|---|---|
| `<regla>` | `<comportamiento>` (`<archivo>:<línea>`) | `<clase o test>` |

## Decisiones que no se reportan

Desvíos del legacy y convenciones ya aprobadas. Los revisores no las vuelven a reportar. Cada una
lleva su efecto y quién la aprobó.

| Decisión | Efecto | Aprobada |
|---|---|---|
| `<decisión>` | `<qué cambia para el cliente>` | `<quién y cuándo>` |

Las colecciones de Postman y otros artefactos derivados se actualizan; no son referencia de
comportamiento.

## Entrega

| Qué | Valor |
|---|---|
| Rama base de una feature | La última rama sin mergear de `.vscode/temporary/0-guides/merge-changes-order.md`; si no hay, `<rama>` |
| Repo de contratos | `<ruta>`, o `no hay` |
| Environments de Postman | `<lista>` |
| Dónde se abre el MR o PR | `<plataforma y repo>` |
| Promoción de ramas | `<rama> → <rama> → <rama>` |

## Revisión de seguridad

`security-reviewer` corre en una feature o commit cuando se cumple alguna de estas condiciones:

- `<por ejemplo, escribe (POST, DELETE) o mueve dinero>`
- `<por ejemplo, expone datos de cuentas>`

Foco de la revisión: `<integridad de importes, datos personales, validación de entrada, …>`.

Decisiones de seguridad ya tomadas que el revisor no repite: `<lista, o ninguna>`.

## Validación de etapas

`phase-validator` verifica cada etapa contra el código real. Datos que necesita del proyecto:

| Qué | Valor |
|---|---|
| Repo de referencia de forma (se compara solo donde el legacy y las decisiones no dicen nada) | `<ruta relativa, o ninguno>` |
| Comando de tests por módulo | `<comando con `<módulo>`>` |
| Variables de entorno que necesitan los tests | `<lista, o ninguna>` |
| Paquetes de código de producción donde no puede haber anotaciones del framework | `<rutas>` |
| Carpetas que nunca entran a un commit | `<por ejemplo, build/, .vscode/>` |

## Equivalencia de piezas

| Legacy | Moderno | Notas |
|---|---|---|
| `<pieza>` | `<pieza>` | `<nota>` |

## Imports

Qué paquetes legacy no tienen equivalente directo y con qué se reemplazan.

| Legacy | Moderno |
|---|---|
| `<import>` | `<import>` |

## Reglas de ArchUnit

Paquete en el que va cada clase y qué puede depender de qué. Lo exige el test de arquitectura del
proyecto.

| Capa | Paquete | Puede depender de |
|---|---|---|
| `<capa>` | `<paquete>` | `<capas>` |

## Forma del código

Cómo se escribe cada pieza (caso de uso, mapper, contrato, controller), tomada de una feature ya
migrada. Un ejemplo corto por pieza.

## Diferencias de framework

Comportamientos del framework legacy que el moderno no tiene por defecto, y qué hace el proyecto
al respecto. Solo entran las que están verificadas en el código legacy.

| Tema | Legacy | Moderno |
|---|---|---|
| `<tema>` | `<comportamiento>` | `<comportamiento>` |

## Tests esperados

Estilo de tests del proyecto y volumen por tipo de pieza. Un comportamiento, un test, en el test
más barato que lo fija.

| Pieza | Test esperado |
|---|---|
| `<pieza>` | `<tipo de test y qué cubre>` |

Si esta sección no existe o el proyecto tiene pocos tests, el plan pregunta el estilo y la
cantidad de tests por endpoint antes de escribir.

## Cuándo preguntar antes de escribir

- Un comportamiento del legacy que la ficha marca `[PENDIENTE]`.
- Una contradicción entre la ficha, la guía y el código legacy.
- Una pieza sin precedente en "Precedentes".
- Un desvío del legacy que no figura en "Decisiones que no se reportan".

## Pasos para migrar una feature

1. Ficha del legacy (`/legacy-analyze`).
2. Plan (`/migrate-feature --plan`) y aprobación.
3. Primitivas o clientes faltantes.
4. Implementación por capas, con tests.
5. Revisión de paridad (`/migration-review`).
6. Commits, contratos y push.

`/modernize-feature` conduce estos pasos.

## Checklist de cierre

- [ ] Los tests del proyecto pasan.
- [ ] Reglas de arquitectura en verde.
- [ ] Documentación de la feature actualizada.
- [ ] Colección de Postman al día.
- [ ] `.vscode/temporary/0-guides/merge-changes-order.md` actualizado.
- [ ] Sin rutas locales ni anotaciones prohibidas en los archivos que entran al commit.
- [ ] `<ítem propio del proyecto>`

## Estado por feature

| Feature | Endpoints | Estado | Ficha |
|---|---|---|---|
| `<feature>` | `<MÉTODO /ruta>` | `<pendiente / migrada / pusheada>` | `.vscode/docs/legacy/<feature>.md` |
