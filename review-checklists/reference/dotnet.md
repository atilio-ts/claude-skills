# .NET (C#)

## Critical: security

- SQL injection: concatenated or interpolated query strings; use parameters or EF Core.
- Command injection: unvalidated input to `Process.Start`.
- Path traversal: user-controlled paths without `Path.GetFullPath` plus prefix check.
- Insecure deserialization: `BinaryFormatter`, `TypeNameHandling.All`.
- Hardcoded secrets or connection strings; use configuration or a secret manager.
- CSRF/XSS: missing `[ValidateAntiForgeryToken]`, unencoded Razor output.

## Critical: error handling

- Empty `catch { }` or `catch (Exception) { }`.
- `catch { return null; }` swallowing the cause.
- `IDisposable`/`IAsyncDisposable` not wrapped in `using`/`await using`.
- Blocking on async: `.Result`, `.Wait()`, `.GetAwaiter().GetResult()`.

## High: async

- Public async API without a `CancellationToken`.
- `async void` outside event handlers.
- Library code missing `ConfigureAwait(false)`.
- Sync-over-async calls that can deadlock.

## High: type safety

- Nullable reference warnings ignored or silenced with `!`.
- Unchecked casts `(T)obj`; use `is`/`as`.
- Magic strings for config keys and routes; use constants or `nameof`.
- `dynamic` in application code.

## High: quality

- Methods over ~50 lines, nesting deeper than 4 levels, classes with several responsibilities.
- Static mutable state; use DI scoping, `ConcurrentDictionary` or `Interlocked`.

## Medium: performance

- String concatenation in loops.
- LINQ allocations in hot paths.
- EF Core N+1 (lazy loading in loops); use `Include`/`ThenInclude`.
- Read-only queries without `AsNoTracking`.

## Medium: practices

- Naming: PascalCase public members, `_camelCase` private fields.
- Immutable value-like models as `record`.
- Services created with `new` instead of constructor injection.
- `IEnumerable` enumerated more than once; materialize it.
- Non-inherited classes not `sealed`.

## Framework checks

- ASP.NET Core: model validation, authorization policies, middleware order, `IOptions<T>`.
- EF Core: migration safety (data loss, long locks), eager loading, `AsNoTracking`.
- Minimal APIs: route groups, endpoint filters, `TypedResults`.
- Blazor: lifecycle, `StateHasChanged` use, JS interop disposal.
