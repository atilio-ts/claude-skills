# migration-review — MQ / AS400 backend

Loaded only when `## Fuentes` of the migration guide says `Backend: mq-as400`. Run this step
between "Endpoint parity" and "Domain rules and errors".

## Step 2b — Primitive parity

For each command the feature uses, compare legacy and modern without packages or imports. The
paths come from `## Fuentes` (legacy logic path and modern root package):

```bash
norm() { expand -t4 "$1" | sed -E -e '/^(package|import) /d' -e 's/[[:space:]]+$//' | sed '/^[[:space:]]*$/d'; }
diff <(norm <ruta legacy de comandos>/<Comando>.java) \
     <(norm modules/infrastructure/src/main/java/<paquete moderno>/infrastructure/contract/<sustantivo>/command/<Comando>.java)
```

Acceptable differences: the ones listed in the diff step of `/migrate-primitive` (imports,
whitespace, `final`, inlining a variable that is only returned, Joda → `java.time` with the
same format, Lombok → getters/setters, a private helper replaced by the same formula from
`application/utils` at the same point). Any change in a primitive number, a `pos +=`, a
length, a padding or the order of the `append` calls is **CRÍTICO**.

## Domain rules and errors

- A backend error code message comes from `error.mq.<code>` in the message bundle of the
  app-directory, outside the project repo.

## Tests

- Command tests build the response field by field with the legacy lengths and cover one
  record, several up to the end marker, and an empty list when it applies.
- Environment failures include no access to the internal artifact repository and no
  app-directory.

## Documentation

- New primitives are in the project's primitive doc.
- Each Postman example uses an `error.mq.<code>` that the command of that endpoint returns.
