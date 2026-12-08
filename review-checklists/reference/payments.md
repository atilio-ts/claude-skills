# Payments, workflows and state machines

Apply when the diff touches amounts, state transitions, retries, queues, consumers or payment files.

## Critical

- Idempotency key checked after processing instead of before any state mutation.
- Amount handled as float/double; money must be a decimal type or integer minor units, with explicit currency and rounding.
- Duplicate delivery of the same message or file produces a second charge, transfer or record.
- A file or message is acknowledged/moved/deleted before its processing is durably committed.
- Secrets, card data or full account numbers written to logs or error messages.

## High

- Illegal state transitions unguarded (for example `CANCELLED -> PROCESSING`); transitions must be validated against an allowed set.
- Non-atomic compensation: rollback or reversal logic that can partially succeed and leave money or state inconsistent.
- State change and its outbound event/message not done atomically (no outbox or transactional publish).
- Retry on a non-idempotent call, or retry without a bounded attempt count.
- Retry with exponential backoff but no jitter (thundering herd).
- No dead-letter or parking path: failed async events are lost or retried forever with no alert.
- External call without timeout inside a transaction or while holding a lock.
- Concurrent processing of the same payment/file without a lock, unique constraint or optimistic version check.

## Medium

- Status stored as free text instead of an enumerated type.
- Missing audit trail of who/what changed a payment state and when.
- Reconciliation impossible: no correlation id linking request, response and file.
- Partial failure of a batch aborts the whole batch, or silently skips items without reporting them.
- Time-sensitive logic using local time or system clock without a single source (cutoff times, expiry).
- No metric or alert on stuck, retried or dead-lettered items.
