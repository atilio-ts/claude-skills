# Silent failures

Zero tolerance for errors that disappear. Apply to every code change.

## Critical

- Empty catch block, or an exception caught and ignored.
- Error converted to `null`, empty list, `false` or a default with no context, so callers cannot tell failure from "no data".
- Failure of a write, payment, file move or message publish treated as success (result not checked, exception swallowed).
- No rollback around transactional work that can fail midway.

## High

- Fallback value that hides a real failure (`.catch(() => [])`, `orElse(default)` on a failed lookup, `getOrDefault` on a missing required setting).
- Log-and-forget: the error is logged but processing continues as if it succeeded.
- Lost cause: rethrow without the original exception or stack trace, or a generic exception replacing a specific one.
- Async work with no error handling: unawaited promise/task, fire-and-forget thread, `async void`, scheduled job whose failure nobody sees.
- Network, file or database call with no timeout and no error handling.
- Retry loop that swallows every attempt's error and returns normally after the last.

## Medium

- Log line without enough context to act on (no id, input or operation).
- Wrong severity: errors logged as info/debug, or expected conditions logged as errors.
- Broad catch (`Exception`, `Throwable`, bare `catch`) where specific exceptions are known.
- Cleanup (close, unlock, delete temp) skipped on the error path.
- Validation failure returns a generic message that hides which input was wrong.
