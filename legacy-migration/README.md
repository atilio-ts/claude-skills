# Migración legacy → moderno

Flujo para migrar endpoints de una API legacy a un proyecto moderno con Clean Architecture.
Mantiene **paridad funcional** con el legacy: mismos endpoints, headers, códigos de error y, si el
backend es AS400, los mismos bytes hacia MQ.

El flujo va de la ficha del legacy al push. Cada etapa la ejecuta un agente con una sola
responsabilidad. La sesión principal pide cada aprobación y deja el estado escrito para retomar
en otra sesión. Todo lo propio de un proyecto (rutas, features, precedentes, criterios de
seguridad, comando de tests) se lee de su guía de migración, `.vscode/docs/migration-guide.md`;
los skills no asumen nada.

---

## Contenido

```
legacy-migration/
├── README.md                  este archivo
├── modernize-feature/         orquestador: de la ficha al push
├── legacy-analyze/            ficha del legacy (fuente de verdad)
├── migrate-feature/           plan, implementación y correcciones
├── migrate-primitive/         port de un comando MQ (solo backend AS400)
├── migration-review/          revisión de paridad; solo reporta
├── agents/                    agentes que usa el orquestador
└── templates/                 plantillas para preparar un proyecto
```

### Skills

| Skill | Qué hace | Se usa solo o desde el orquestador |
|---|---|---|
| `/modernize-feature` | Conduce la migración completa de una feature: rama, plan, primitivas, implementación, pruebas, revisión, commits, contratos, revisión final y push | Punto de entrada habitual |
| `/legacy-analyze` | Escribe o actualiza la ficha `.vscode/docs/legacy/<feature>.md` con endpoints, headers, flujo, primitivas, reglas y errores, todo citado `archivo:línea` | Los dos |
| `/migrate-feature` | Arma el plan (`--plan`), implementa el plan aprobado en las cuatro capas con tests y docs (`--apply`) y corrige hallazgos elegidos (`--fix`) | Los dos |
| `/migrate-primitive` | Porta un comando MQ con el layout idéntico byte a byte, su test y su documentación | Los dos (solo AS400) |
| `/migration-review` | Compara lo migrado contra la ficha y el legacy: endpoints, primitivas, reglas, errores, arquitectura, tests y docs. No corrige | Los dos |

### Agentes

| Agente | Etapa | Usa | Escribe |
|---|---|---|---|
| `legacy-analyst` | 0 | `/legacy-analyze` | La ficha del legacy |
| `feature-implementer` | 2a, 2c, 4b | `/migrate-feature`, `/tdd` | `plan.md`, código, tests, docs, `implementation-notes.md` |
| `primitive-porter` | 2b | `/migrate-primitive` | El comando, su test y `primitivas/<Comando>.md` |
| `parity-reviewer` | 4, 8 | `/migration-review` | `review/<n>-paridad.md` |
| `security-reviewer` | 4 | `/sec-audit` | `review/<n>-seguridad.md` |
| `contract-syncer` | 7 | `/contract-repo-sync` | Cambios en el repo de contratos y `contratos.md` |
| `delivery-checker` | 8 | `/commit-message` (formato de los mensajes) | Checklist de cierre (solo lectura) |
| `phase-validator` | 0, 2a, 2b, 2c, 4b, antes de G3 | — | `validacion/<etapa>.md` con veredicto `VERDE` o `ROJO` |

Los agentes no pueden preguntar al usuario. Si algo los bloquea, lo escriben en su archivo de
salida y terminan; el orquestador lo muestra y pregunta.

`/tdd`, `/sec-audit`, `/contract-repo-sync`, `/commit-message`, `/user-story` y `/comment-story`
no están en esta carpeta: instalarlos aparte si se quiere el flujo completo.

---

## Cómo funciona

### Etapas y aprobaciones

```
 0 Preparación ── ficha del legacy (legacy-analyst) + historia (/user-story)
 │
 1 Rama ───────── base = última rama sin mergear de merge-changes-order.md
 │
 2a Plan ──────── feature-implementer --plan ──────────────────────────► [G1] aprobar plan
 │
 2b Primitivas ── un primitive-porter por comando faltante, en paralelo (solo AS400)
 │
 ├─ por cada commit del plan ─────────────────────────────────────────────────────────┐
 │  2c Implementación ── feature-implementer --apply --commit <n>                      │
 │  3  Pruebas ───────── suite completa + Postman                                     │
 │  4  Revisión ──────── parity-reviewer ∥ security-reviewer ∥ CodeRabbit ──► [G2]    │
 │  4b Correcciones ──── feature-implementer --fix + re-revisión de lo corregido       │
 │  5-6 Commit ───────── /commit-message + /comment-story ─────────────────► [G3]     │
 └─────────────────────────────────────────────────────────────────────────────────────┘
 │
 7 Contratos ──── contract-syncer en el repo de contratos ────────────► [G4]
 │
 8 Revisión final ─ parity-reviewer sobre la feature completa + delivery-checker
 │
 9 Push ────────── API y contratos ───────────────────────────────────► [G5]
```

| Gate | Qué se aprueba |
|---|---|
| G1 | El plan: equivalencias legacy → moderno, archivos, desvíos, primitivas y clientes faltantes, commits propuestos |
| G2 | Cada hallazgo de revisión: `corregir` o `descartar (motivo)` |
| G3 | Cada commit: archivos y mensaje |
| G4 | El commit en el repo de contratos |
| G5 | Cada push (API y contratos por separado) |

Ningún gate se da por aprobado por una respuesta anterior. Al terminar cada etapa el orquestador
actualiza `estado.md`, reporta en pocas líneas y espera la orden para seguir.

### Validación de etapas

Al cerrar las etapas 0, 2a, 2b, 2c y 4b, y antes de G3, el orquestador lanza `phase-validator`
con la etapa, la carpeta, la base, el número de commit y el reporte del agente. El validador
comprueba contra el código real que lo reportado es cierto y respeta el plan, las decisiones del
usuario, el legacy y la arquitectura. Con `ROJO`, se relanza el agente de la etapa con
`<carpeta>/validacion/<etapa>.md`; un segundo `ROJO` seguido detiene el flujo. El gate se pide
solo con `VERDE`. Lo que necesita del proyecto (repo de referencia de forma, comando de tests,
carpetas que no entran a un commit) está en `## Validación de etapas` de la guía.

### Ciclo por commit

Los endpoints de una feature suelen tocar los mismos archivos (controller, handler, tests), así
que no se pueden separar en commits después. El plan define los commits de antemano (en general,
uno por endpoint) y cada uno recorre implementación, pruebas, revisión y commit antes de pasar
al siguiente.

Si un commit necesita un cliente que no es MQ (REST, SOAP), lleva su propio sub-plan
`plan-<n>-<tema>.md`. Si ese cliente lo necesitan varias features, va en una rama previa sin
endpoints (`<sustantivo>-integration/`).

### Revisión

La etapa 4 corre en paralelo:

- `parity-reviewer`, siempre, con contexto limpio: mide contra el legacy, no contra el plan.
- `security-reviewer`, si el commit cumple una condición de "Revisión de seguridad" de la guía del
  proyecto (por ejemplo, escribe o mueve dinero).
- CodeRabbit, si el CLI `coderabbit` está disponible. Si no está, el orquestador sugiere
  instalarlo y sigue sin él.

Los hallazgos se consolidan en `review.md`. Además, se pide una revisión manual del diff. A cada
revisor se le pasan las decisiones ya aprobadas para que no las repita.

---

## Estructura de trabajo

Cada feature se trabaja como una historia: una carpeta por rama, con su historia, su plan, su
estado, sus revisiones y los comentarios que la mantienen al día. Las ramas se apilan para
adelantar trabajo mientras las anteriores esperan merge. Todo vive en `.vscode/` del proyecto,
fuera de git.

```
.vscode/
├── CLAUDE.md
├── docs/
│   ├── migration-guide.md         guía de migración del proyecto
│   └── legacy/<feature>.md        ficha de cada feature legacy
└── temporary/
    ├── 0-guides/
    │   ├── merge-changes-order.md ramas apiladas, Merge Queue, Change Log, pares de contratos
    │   └── pendientes.md          pendientes de código y de decisión, transversales
    ├── <NN>-<feature>/            una carpeta = una rama feature/<feature>
    │   ├── user-story.md          historia (/user-story)
    │   ├── comentarios.md         comentarios de avance (/comment-story)
    │   ├── estado.md              estado de cada etapa y SHA de cada commit
    │   ├── plan.md                plan aprobado en G1
    │   ├── plan-<n>-<tema>.md     sub-plan de un commit
    │   ├── primitivas/<Comando>.md layouts portados en 2b
    │   ├── implementation-notes.md qué hizo cada commit
    │   ├── review.md              hallazgos y decisión de G2
    │   ├── review/<n>-*.md        salida de cada revisor
    │   ├── validacion/<etapa>.md  veredicto de phase-validator
    │   └── contratos.md           cambios en el repo de contratos
    └── <sustantivo>-integration/  rama previa sin endpoints
```

- **`merge-changes-order.md`** es la fuente de la base de cada rama. Cada feature sale de la
  última rama sin mergear, y se mergean en el orden de la tabla. Cada rama de la API tiene su par
  con el mismo nombre en el repo de contratos.
- **`estado.md`** permite retomar: `/modernize-feature <feature>` lee la carpeta y sigue desde la
  primera etapa sin completar.
- **Historia y comentarios.** La historia se genera en la etapa 0. En cada hito (plan aprobado,
  commit, push, verificación en el ambiente de pruebas) se redacta un comentario en
  `comentarios.md`. El flujo no publica nada en el tracker.

---

## Instalación

Cada skill es una carpeta y cada agente un archivo `.md`. Se instalan por symlink, así un
`git pull` del clon de este repo los actualiza.

Los skills son globales. Los agentes se enlazan solo en los proyectos que migran, para no cargar
sus descripciones en todas las sesiones:

```bash
REPO=<ruta del clon de este repo>

"$REPO/install.sh"      # skills globales; no enlaza los agentes de esta carpeta

cd <proyecto>           # raíz del repo que migra
"$REPO/install.sh" --src "$REPO/legacy-migration" --dest .vscode/.claude \
  --only contract-syncer,delivery-checker,feature-implementer,legacy-analyst,parity-reviewer,phase-validator,primitive-porter,security-reviewer
```

`/custom-init --migration` hace el segundo paso. `.claude/agents` tiene que apuntar a
`.vscode/.claude/agents` (lo enlaza `/custom-init`); si el proyecto no usa `.vscode/.claude`, el
destino es `.claude`. Las dos carpetas van en `.git/info/exclude`, nunca en `.gitignore`.

Requisitos en la máquina: `git`, `rg` (ripgrep) y las herramientas de build del proyecto.
`coderabbit` es opcional.

### Actualizar

- `git pull` en el clon de este repo. Los symlinks toman el cambio al instante.
- Solo hace falta volver a enlazar si se agregó un skill o un agente; los agentes, en cada proyecto.

---

## Preparar un proyecto

1. **Guía de migración.** Copiar `templates/migration-guide.md` a
   `.vscode/docs/migration-guide.md` y completar las secciones obligatorias:

   | Sección | Qué lleva |
   |---|---|
   | `## Fuentes` | Rutas al legacy y a los repos hermanos, librerías y versiones, paquetes raíz legacy y moderno, clase base de los comandos MQ, `Backend:` (`mq-as400`) |
   | `## Features` | Feature → controller y services legacy |
   | `## Precedentes` | Qué clase ya migrada copiar para cada tipo de endpoint o cliente |
   | `## Reglas del dominio` | Reglas que la revisión verifica contra el legacy |
   | `## Decisiones que no se reportan` | Desvíos y convenciones ya aprobadas |
   | `## Entrega` | Repo de contratos, rama base, environments de Postman, dónde se abre el MR |
   | `## Revisión de seguridad` | Cuándo corre `security-reviewer` y en qué se enfoca |
   | `## Validación de etapas` | Repo de referencia de forma, comando de tests por módulo, carpetas que no entran a un commit |
   | `## Imports`, `## Reglas de ArchUnit`, `## Forma del código`, `## Diferencias de framework`, `## Tests esperados`, `## Checklist de cierre`, `## Estado por feature` | Las convenciones de la capa moderna |

   Si falta una sección obligatoria, el skill se detiene y la nombra.
2. **Notas de trabajo.** Copiar `templates/merge-changes-order.md` y `templates/pendientes.md` a
   `.vscode/temporary/0-guides/`. `templates/estado.md` lo usa el orquestador como modelo para
   cada carpeta `<NN>-<feature>/`.
3. **Legacy local.** Clonar los repos legacy y las librerías en las rutas que declara "Fuentes".
   Solo se leen.

### Tests

El flujo sigue el estilo de tests que ya usa el proyecto ("Tests esperados" de la guía). Si el
proyecto tiene pocos tests o no tiene guía, el plan pregunta qué estilo y cuántos tests por
endpoint antes de escribir. `/tdd` fija el ritmo (cada test se ve fallar antes del código), no la
cantidad ni el estilo.

---

## Uso

### Migrar una feature

```
/modernize-feature <feature> "<MÉTODO> /v1/<path>"   # endpoints puntuales
/modernize-feature <feature>                        # todos los endpoints pendientes
/modernize-feature <feature> --desde 4              # retoma desde una etapa
```

La primera vez crea `.vscode/temporary/<NN>-<feature>/` y `estado.md`. Las siguientes, retoma
desde la primera etapa sin completar.

### Usar un skill suelto

```
/legacy-analyze <feature>                 # ficha nueva
/legacy-analyze <feature> --update        # re-verifica una ficha existente
/migrate-primitive <Comando> --sustantivo <sustantivo>
/migrate-feature <feature> "<MÉTODO> /v1/<path>"     # modo interactivo: plan, confirmación, implementación
/migration-review <feature>               # revisión contra la base de la guía
```

### Qué esperar en cada pausa

En cada gate el orquestador muestra el archivo que se aprueba (plan, `review.md`, archivos y
mensaje del commit) y pregunta. Cada pregunta explica qué hace el legacy (`archivo:línea`), qué
pasaría con cada opción (qué responde la API, qué cambia para el cliente, costo) y cuál se
recomienda.

---

## Reglas del flujo

- **El legacy es la fuente de verdad.** Cada header, regla, código de error y layout sale del
  código legacy citado `archivo:línea`. Nada se deduce del framework ni se completa por analogía
  con otro comando.
- **Desvíos solo aprobados.** Una diferencia con el legacy se avisa con su efecto y su
  alternativa, y se aplica solo si figura en el plan aprobado.
- **Paso a paso.** Se termina la etapa pedida y se espera la orden. Nada se encadena por ser lo
  lógico: ni agentes, ni rebases, ni commits.
- **Cada commit y cada push tienen su propia aprobación.** Los mensajes salen de
  `/commit-message`.
- **Causa en una librería compartida.** Si un problema nace en una librería compartida, se dice
  antes de proponer un parche en el proyecto: el arreglo de raíz es una versión nueva de la
  librería.
- **Un comportamiento, un test.** En el test más barato que lo fija.
- **Nada para callar al IDE.** Ni anotaciones, ni campos, ni comentarios generados que solo
  existen para quitar un warning.
- **Artefactos derivados.** Las colecciones de Postman y similares se actualizan; no son
  referencia de comportamiento.
- **Dos fallos seguidos de pruebas en la misma etapa:** se detiene y se muestra el fallo.

---

## Relación con otros skills

| Skill | Relación |
|---|---|
| `/contract-repo-sync` | Lo usa `contract-syncer` en la etapa 7 |
| `/sec-audit` | Lo usa `security-reviewer`, sobre los cambios sin commitear |
| `/tdd` | Lo usa `feature-implementer` para el ritmo rojo → verde → refactor |
| `/commit-message`, `/user-story`, `/comment-story` | Mensajes de commit, historia y comentarios |

---

## Contribuir

- **Los skills funcionan siempre juntos.** Todo cambio en un skill revisa en el mismo PR a los
  que lo usan: flags entre skills (`--plan`, `--apply`, `--fix`, `--commit`, `--recheck`,
  `--salida`), formato de los archivos que se pasan, nombres de secciones de la guía y de
  `templates/`, y agentes que cargan el skill cambiado.
- **Versión.** Subir `version` en cada skill que cambia. Un cambio en un agente o en una
  plantilla sube la de `modernize-feature`.
- **Contenido agnóstico.** Sin nombres de clientes, empresas ni proyectos; lo propio de cada
  proyecto va en su guía de migración.
- **Idioma.** Las instrucciones de los skills y agentes van en inglés; lo que generan para
  personas (fichas, planes, revisiones, historias, comentarios) va en español.
