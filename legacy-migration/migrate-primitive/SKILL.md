---
name: migrate-primitive
version: 1.0.0
description: |
  Ports one legacy MQ command (a command class for an AS400 core) to the infrastructure
  module of the modern project, with the primitive layout identical byte for byte, its unit
  test and its documentation in the project's primitives doc. Presents a plan and waits for
  confirmation before writing. Only for projects whose guide says Backend: mq-as400. Use when
  a feature being migrated needs an AS400 primitive that is not ported yet.
trigger: /migrate-primitive
allowed-tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
---

# /migrate-primitive

Ports a legacy command that talks to the AS400 core without changing its behavior. Primitives
move account data and money: a shifted offset is a production bug, so the central rule is
**same layout, same order, same padding**.

## Usage

```
/migrate-primitive <Command>
/migrate-primitive <Command> --sustantivo <noun>
/migrate-primitive <CommandA> <CommandB>
```

`--sustantivo` sets the subpackage `<modern root package>.infrastructure.contract.<noun>.command`
(the package rule comes from `## Reglas de ArchUnit`). If it is missing, the plan proposes one.

### Mode `--apply <folder>`

```
/migrate-primitive <Command> --sustantivo <noun> --apply <folder>
```

Used by `/modernize-feature` in stage 2b, with the primitive already approved in the feature's
`plan.md` and several commands being ported in parallel. It changes:

- Step 2: where manual mode stops to ask, write the reason to `<folder>/primitivas/<Command>.md`
  and finish.
- Step 5: the plan is not shown and nothing waits; port directly.
- Step 8: only the normalized `diff`. **Do not run the build tool**: other commands are being
  ported in the same repo; the orchestrator runs the suite.
- Step 9: do not edit the primitives doc. The request and response layout, the `diff` result and
  the inherited bugs go to `<folder>/primitivas/<Command>.md`, in Spanish, with the format of
  the sections of the primitives doc.

---

## Step 1 — Load the migration guide

Read the project `.vscode/CLAUDE.md` and the migration guide `.vscode/docs/migration-guide.md`.
If the guide does not exist, suggest filling it from `templates/migration-guide.md` of this flow
and stop.

Read `## Fuentes`, `## Precedentes`, `## Imports`, `## Reglas de ArchUnit` and
`## Tests esperados`. If `## Fuentes` is missing, or its `Backend:` is not `mq-as400`, stop and
say so. `## Fuentes` gives the legacy services path, the modern root package and the modern
libraries and versions.

## Step 2 — Locate the legacy command

```bash
rg --files <legacy services path> | rg -e '/<Command>\.java$'
```

- If it is not there, look in the rest of the legacy sources from `## Fuentes`. If it appears
  in another library, **stop and ask**: it may have to be ported to the shared modern libraries
  instead of this project.
- If it appears nowhere, stop and say so. Do not rebuild a command from how it is used.
- If the class does not implement `<CommandBase>` (for example a SOAP client), it is not a
  primitive: stop and explain that it is resolved as a separate contract inside
  `/migrate-feature` (the "missing clients, not MQ" part of its plan), following the
  `## Precedentes` row for clients that are not the main backend.

If a sheet `.vscode/docs/legacy/<feature>.md` includes this primitive, read it.

## Step 3 — Check it is not ported yet

```bash
rg -l -e 'class <Command>' -e 'NRO_PRIMITIVA = "<number>"' <modern infrastructure module>/src
```

If it exists, compare it with the legacy (Step 8) and report the differences instead of
porting it again.

## Step 4 — Analyze the legacy command

Read the whole class and record:

- Primitive number and constants.
- Fields and constructor: what arrives as a parameter and what is accumulated while parsing.
- `makeRequest()`: every `append` in order, with length and padding (`leftPad`/`rightPad`,
  `PADDING_CHAR`, zeros).
- `processResponse()`: every `pos +=`, the end-of-list condition, error-code handling and
  thrown exceptions.
- Classes it uses: models it fills, utilities, date libraries, code generators.

Resolve every import with `## Imports`. If the command fills a legacy model that does not exist
yet in the modern domain, that model goes into the plan.

## Step 5 — Present the plan and wait for confirmation

Show, without writing any file:

```
Primitive <number> — <Command>
Legacy:  <legacy path>/commands/<Command>.java
Target:  <modern infrastructure module>/src/main/java/<package path>/contract/<noun>/command/<Command>.java
Test:    <modern infrastructure module>/src/test/java/<package path>/contract/<noun>/command/<Command>Test.java

Imports:
  <legacy import>  → <modern import>

New models: <path> (fields: ...)

Request:  <primitive> + <user> + <field>(<length>, <padding>) + ...
Response: prefix <lengths>, then <field>(<length>) ...

Changes from the legacy: <only those of the list in Step 6>
```

The number and layouts are the real ones from Step 4. **Do not continue until the user
confirms.**

## Step 6 — Port

Location: the package under the modern infrastructure module that `## Reglas de ArchUnit`
assigns to contract commands, in `contract/<noun>/command/`.

Take the shape from the closest already ported command in the same module, starting from the
`## Precedentes` row for backend commands. If there is none yet, the shape is set by
`<CommandBase>` and the sections of the primitives doc.

Only allowed changes from the legacy:

- Package and imports, per `## Imports`.
- Tabs to 4 spaces and a space after commas.
- `private final` on fields that are only assigned in the constructor.
- Inline of a local variable that is only returned (`return new StringBuilder(...).toString();`).
- Joda → `java.time`, keeping exactly the same date format in the string.
- Lombok → explicit getters/setters.
- A private helper that repeats a formula already in the application utilities → a call to that
  utility at the same point.

Everything else is kept: offsets, lengths, field order, padding, constants, reads that only
advance `pos` (for example `ParseUtils.parseString(response, pos, pos += 8);` to skip a field),
the end condition and exceptions. Inline offset comments that already existed in the legacy may
stay; do not add new comments.

The command neither gains nor loses logic: if the legacy hashes or normalizes while parsing,
that stays in the command; if the service does it, it goes in the application layer, not in the
command.

If the legacy has something that looks like a bug (a length that does not match another
command, a field that is parsed and not used), port it anyway and report it in the final
output.

## Step 7 — Test

`<Command>Test` in the mirror package under `src/test`, following the test of the closest
already ported command, and the style fixed by `## Tests esperados`. Every command has its own
test, including the create and delete ones. Build the response field by field with the
`rightPad`/`leftPad` utilities and the legacy lengths.

Minimum cases:

- `makeRequest` starts with the primitive number and contains each field with its length.
- Response with one record.
- If the response is a list: several records cut at the end marker, and an empty list.
- If the legacy handles error codes in the response: one case per branch.
- If it parses dates: the result does not depend on the JVM time zone or on today's date (fix
  them in the test).

Test names follow the language and casing of the existing tests of the module.

## Step 8 — Verify parity

Compare legacy and modern without packages or imports:

```bash
norm() { expand -t4 "$1" | sed -E -e '/^(package|import) /d' -e 's/[[:space:]]+$//' | sed '/^[[:space:]]*$/d'; }
diff <(norm <legacy>) <(norm <modern>)
```

The only acceptable differences are those of Step 6. Any other one is fixed or reported.

Then run the command's test and the architecture test with the test command in the project's
`CLAUDE.md`, scoped to the infrastructure module.

## Step 9 — Document

In the primitives doc (the one the project's `CLAUDE.md` docs index lists; if there is none,
ask where it goes): add the row to the primitives table and a section with the request and
response layout, in the same format as the existing ones. If the project has a tests doc that
lists tests, add the new test to it.

---

## Never invent

- No length or offset is deduced: all of them come from the legacy command.
- If the legacy depends on a class without available sources, stop and ask.
- Do not change the versions of the shared libraries (`## Fuentes`) in the build file without
  explicit confirmation.
- If the root cause of a problem is in a shared library, say so before patching the project.

## Style

- Same style as the existing commands of the module. No new explanatory comments, and no
  comment longer than one line without prior approval.
- Accents intact in tests and docs.
- No mention of tools or of how the code was generated.
- Do not commit.

## Final output

- Files created or modified, with paths.
- Result of the normalized `diff` (empty or the allowed differences).
- Test results.
- Possible bugs inherited from the legacy, if any.

With `--apply`: the path of `<folder>/primitivas/<Command>.md` and one line with the `diff`
result.
