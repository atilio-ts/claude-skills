# Backend mq-as400

Loaded by `/legacy-analyze` when `## Fuentes` of the guide says `Backend: mq-as400`. The
backend is an AS400 core reached over IBM MQ with fixed-width messages ("primitives"), each
one a class implementing `<CommandBase>`.

Paths below come from the `## Fuentes` table: "Lógica legacy" for the commands and
"Configuración legacy" for the configuration repo.

## Step 4 additions — commands, configuration, messages

For each command the flow calls, under the legacy services path:

- Primitive number, constructor fields and which of them come from the caller.
- The exact build of `makeRequest()`: order, length and padding of every field (user appended
  with its helper, `leftPad`/`rightPad`, padding char, zeros).
- The parse of `processResponse()`: offsets, lengths, end-of-list condition, error codes and
  thrown exceptions. Reads that only advance `pos` also count.
- Configuration read with `@Value`/`getProperty`: look for the key in the configuration repo
  (`cfg/<application>/`) and cite it.
- Error messages: look for the keys (`error.mq.<code>`) in `cfg/messages/messages.properties`
  of the same repo and cite them.

If a command belongs to a library outside the legacy services path, record where it lives; it
may have to be ported to the shared library instead of the project.

If a class used by the flow does not implement `<CommandBase>` (a SOAP or REST client),
it is not a primitive: record it under `Dependencias externas`.

## Sheet sections

### Primitivas

One block per command, in Spanish:

```markdown
### <número> — `<Comando>`

Request: `<primitiva>` + <usuario> + ... (`<archivo>:<línea>`)

| Campo respuesta | Offset | Largo |
|---|---|---|
```

A layout without a citation does not enter the sheet.

### Configuración y mensajes

Table of keys read (key, value found, `<archivo>:<línea>`) and of `error.mq.<code>` messages
the flow can raise. A key that is not in the configuration repo goes to `Pendientes` as
`[PENDIENTE: ...]`.
