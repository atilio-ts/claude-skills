# Java (Spring Boot and Quarkus)

Tags: [SPRING] and [QUARKUS] apply only to that framework; untagged applies to both.

## Critical: security

- SQL injection: string concatenation in queries; use bind parameters ([SPRING] `@Query`, `JdbcTemplate`; [QUARKUS] Panache queries, `createNativeQuery`).
- Command injection: user input to `ProcessBuilder` or `Runtime.exec`.
- Code injection: user input to `ScriptEngine.eval`.
- Path traversal: user input in `new File`, `Paths.get`, `FileInputStream` without canonical-path validation.
- Hardcoded secrets in source; they must come from environment or a secrets manager.
- Passwords, tokens or personal data in log calls.
- Request body accepted without Bean Validation ([SPRING] `@RequestBody` without `@Valid`; [QUARKUS] body or `@BeanParam` without `@Valid`).
- CSRF disabled without a documented reason (stateless token APIs excepted).

## Critical: error handling

- Empty catch or `catch (Exception e) {}`.
- `Optional.get()` without a check; use `orElseThrow` ([QUARKUS] `findByIdOptional(id).get()`).
- No central exception handling ([SPRING] `@RestControllerAdvice`; [QUARKUS] `ExceptionMapper`).
- Wrong HTTP status: 200 with null body instead of 404; missing 201 on creation.

## High: architecture

- [SPRING] `@Autowired` on fields; constructor injection is required.
- [QUARKUS] `@Singleton` where `@ApplicationScoped` is needed (no proxy, breaks interception and laziness).
- Business logic in controllers/resources instead of the service layer.
- `@Transactional` on the wrong layer; [SPRING] read-only service methods without `readOnly = true`; [QUARKUS] Panache mutations outside a transaction.
- JPA/Panache entity returned directly from an endpoint; use a DTO or record.
- [QUARKUS] Blocking I/O on a reactive or `@NonBlocking` path.

## High: persistence

- N+1: `FetchType.EAGER` on collections or lazy access in loops; use `JOIN FETCH` or entity graphs.
- Unbounded list endpoints without pagination.
- `@Query` that mutates data without `@Modifying` and `@Transactional`.
- `CascadeType.ALL` with `orphanRemoval = true` without clear intent.
- [QUARKUS] Mixing `PanacheEntity` and `PanacheRepository` in one bounded context.
- [QUARKUS] Panache MongoDB: unbounded `listAll()`, blocking client on reactive path, `_id` mapping not explicit, no index on queried fields, multi-document writes without a `ClientSession`.

## Medium: concurrency and state

- Mutable non-final fields in singleton beans.
- Unbounded async execution: [SPRING] `@Async`/`CompletableFuture` without a custom executor; [QUARKUS] raw `ExecutorService` instead of `ManagedExecutor`.
- Long-running `@Scheduled` methods blocking the scheduler; [QUARKUS] no `concurrentExecution = SKIP`.
- [QUARKUS] `Uni`/`Multi` pipelines subscribed more than once or sharing mutable state.

## Medium: idioms and performance

- String concatenation in loops; raw generic types.
- `instanceof` followed by a cast where pattern matching is available.
- Service layer returning null instead of `Optional`.
- NoSQL: document shape changed without a versioned migration, large blobs embedded, no TTL on expiring data.

## Medium: tests

- [SPRING] `@SpringBootTest` for unit tests (prefer slices); service tests without `MockitoExtension`.
- [QUARKUS] `@QuarkusTest` for unit tests; `@InjectMock` outside CDI integration tests.
- `Thread.sleep` in tests; use Awaitility.
- Test names that say nothing (`testFindUser`).
