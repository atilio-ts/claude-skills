# React

React-specific only; generic type, async and Node concerns live in `typescript.md`.

## Critical: security

- `dangerouslySetInnerHTML` with unsanitized input; sanitize at the same call site with an allowlist sanitizer.
- `href`/`src` from user input without scheme validation (`javascript:`, `data:`).
- Server Action (`"use server"`) without schema validation of its input; treat it as a public endpoint.
- Private key or token in client-exposed env vars (`NEXT_PUBLIC_*`, `VITE_*`, `REACT_APP_*`).
- Session tokens in `localStorage`/`sessionStorage`; use httpOnly cookies.

## Critical: hook rules

- Hook called conditionally, in a loop, or after an early return.
- Hook called outside a component or custom hook.
- State mutated directly (`state.push(x)` then `setState(state)`).

## High: hook correctness

- Missing dependency in `useEffect`/`useMemo`/`useCallback`; every `exhaustive-deps` disable needs a reason.
- Effect used to derive state that can be computed during render.
- Effect without cleanup: subscriptions, intervals, listeners, fetch without `AbortController`.
- Stale closure in async handlers or intervals; use a functional updater or ref.
- Custom hook not prefixed `use`.
- Project lacks `react-hooks/rules-of-hooks` and `exhaustive-deps` lint rules.

## High: server/client boundary (App Router)

- Server-only module or DB client imported into a `"use client"` file.
- `"use client"` pulling in a tree that does not need it.
- Full records (hashes, tokens) passed from a Server Component to a Client Component.
- Server Action without an authorization check.

## High: accessibility

- `<div onClick>` instead of a button; no keyboard access.
- Input without label (`htmlFor`, `aria-label`, `aria-labelledby`).
- `<img>` without `alt` (`alt=""` for decorative).
- `target="_blank"` without `rel="noopener noreferrer"`.
- ARIA misuse: roles overriding native semantics, disclosure widgets without `aria-expanded`/`aria-controls`.
- Skipped heading levels; color as the only error indicator.

## High: rendering and state

- `key={index}` in dynamic lists.
- Same data duplicated across two states, or state plus a computed copy.
- Chains of effects that set state and trigger other effects.
- State initialized from a prop without a `key` to reset it.

## Medium

- Over-memoization with no measured gain; inline objects or functions passed to memoized children.
- Heavy synchronous work in render; 50+ row lists without virtualization.
- Suspense only at the route root; high-frequency values in context.
- Form without a `<form>` element, `onSubmit` without `preventDefault`, inputs without `name`.
- Prop drilling beyond 3 levels; components over ~200 lines; new class components.
