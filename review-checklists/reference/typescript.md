# TypeScript and JavaScript

## Critical: security

- `eval` or `new Function` with user input.
- XSS: user input to `innerHTML`, `document.write`.
- SQL/NoSQL injection: concatenated queries; use parameters or the ORM.
- Path traversal: user input in `fs`/`path.join` without `path.resolve` plus prefix check.
- Hardcoded secrets; use environment variables.
- Prototype pollution: merging untrusted objects without schema validation.
- `child_process` with user input without an allowlist.

## High: type safety

- `any` without justification; use `unknown` and narrow.
- Non-null assertion `value!` without a guard.
- `as` casts that silence an error instead of fixing the type.
- `tsconfig` changes that weaken strictness.

## High: async

- Promises neither awaited nor caught; floating promises in handlers or constructors.
- `array.forEach(async fn)`; use `for...of` or `Promise.all`.
- Sequential `await` in loops for independent work.

## High: error handling

- Empty `catch`.
- `JSON.parse` without try/catch.
- Throwing non-Error values.
- Async or data-fetching React subtrees without an error boundary.

## High: idioms and Node

- Module-level mutable state; `var`; `==` instead of `===`.
- Public functions without explicit return types.
- Mixing callbacks with `async/await`.
- Sync `fs` calls in request handlers.
- External data without schema validation (zod, joi, yup).
- `process.env` read without startup validation.
- `require()` mixed into ESM without clear intent.

## Medium

- Inline objects/arrays as props causing re-renders; N+1 calls inside loops.
- Whole-library imports (`import _ from 'lodash'`).
- `console.log` left in production code; use a structured logger.
- Magic numbers and strings; `a?.b?.c?.d` with no fallback.
- Inconsistent naming (camelCase values, PascalCase types and components).
- React diff: also read `react.md`.
