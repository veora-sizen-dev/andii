# 10 · Rate limits and resilience: fail predictably, not catastrophically

## Rate limiting is a product decision

A limit is a promise: "this many requests per window, then 429 with a retry hint". Choose limits from
capacity tests and business tiers, not from a random number. Separate:

- **Throughput limits** — requests per second/minute per IP, user, tenant and route.
- **Concurrency limits** — in-flight requests/jobs per tenant; protects the event loop and DB pool.
- **Quota limits** — monthly API calls/storage/function invocations per plan; usually 402/403 with a
  quota code, not 429.
- **Abuse limits** — login attempts, password resets, invite sends, upload slots; often failures-only
  and much stricter.

## Token bucket, explained once

A bucket holds `capacity` tokens and refills at `refillPerSecond`. Each request removes one token. If
the bucket is empty, the request is rejected with a retry hint. It allows bursts up to capacity while
enforcing a long-run average.

```text
tokens = min(capacity, tokens + elapsed * refillPerSecond)
if tokens >= 1: tokens -= 1; allow
else: retryAfter = ceil((1 - tokens) / refillPerSecond); reject
```

The reference implementation is `src/rate-limit/token-bucket.ts`; guards apply it per IP and per
`tenant:subject:route` with separate read/write budgets (`src/rate-limit/rate-limit.guard.ts`). It
emits `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` on every response and
`Retry-After` on 429.

### Key design

| Key | Protects | Caveat |
|---|---|---|
| `ip:<ip>:<route>` | Anonymous floods, credential stuffing | NAT/proxy can group many users; use trusted proxy config |
| `sub:<tenant>:<sub>:<route>` | One user hammering one endpoint | Token refresh/clock skew can multiply identities |
| `tenant:<tenant>:<route>` | Noisy tenant | A tenant with many users may hit it legitimately; make it generous |
| `api-key:<keyId>` | Machine clients | Rotate keys; do not log them |
| `global:<route>` | Database/overall protection | Last resort; can cause self-DoS |

Order matters: authenticate first when possible so the subject key is trustworthy; keep a coarse
IP limit before auth to cover anonymous endpoints. Do not let a spoofed `X-Forwarded-For` choose the
key; trust only a configured proxy chain.

### Distributed limiter

An in-memory bucket is per process. With N replicas, the effective limit is N × capacity. Use Redis
with an atomic Lua script (or a managed limiter) that reads, refills, decrements and sets TTL in one
round trip. Include the route/tenant in the key and a random jitter on TTL to avoid synchronized
expiry. If Redis is unavailable, decide the failure mode explicitly: fail-open with a local fallback
(availability) or fail-closed (safety). The reference Appwrite limiter fails open on limiter outage
and logs it (`app/controllers/shared/api.php`); that is a deliberate availability choice, not a
default for every product.

### Headers and client behavior

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 2
X-RateLimit-Limit: 20
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 2
Content-Type: application/problem+json

{"type":"https://errors.example.com/rate_limited","title":"Too Many Requests","status":429,
 "detail":"Request budget exhausted for this route.","code":"rate_limited","traceId":"..."}
```

Android clients should honor `Retry-After`, use exponential backoff with jitter, and never retry a
non-idempotent request without an idempotency key. Surface a friendly "try again in a moment" rather
than a silent spinner.

## Retries that do not make outages worse

Retry only when:

- The operation is idempotent or has an idempotency key.
- The error is transient (`408`, `429`, `500`, `502`, `503`, `504`, network timeout).
- You have a bounded budget (attempts and total deadline).
- Backoff includes jitter, so all clients do not retry at once.

```text
delay = min(cap, base * 2^attempt) * random(0.5, 1.0)
```

Do not retry `400`, `401`, `403`, `404`, `409`, `422`; fix the request or re-authenticate. Do not
retry inside a transaction that may have partially applied; use the idempotency store/outbox.

## Timeouts and deadlines

Every network call needs a timeout, and the timeout budget must fit the caller's deadline. If the
client gives you 2 seconds, do not call a dependency with a 10-second timeout. Propagate a deadline
header (for example `X-Request-Deadline` or gRPC deadline) and check it before starting more work.

| Call | Typical timeout | Notes |
|---|---|---|
| Client → API | 10–30 s | Mobile networks are slow; use per-operation timeouts |
| API → DB | 1–5 s | Set statement timeout; long reports go async |
| API → cache | 50–200 ms | Fail fast and fall back to DB |
| API → external provider | 2–10 s | Circuit breaker; no unbounded retries |
| Worker job | Per job type | Heartbeat/visibility timeout |

## Circuit breakers and bulkheads

A circuit breaker stops calling a failing dependency after a threshold, then probes half-open. It
prevents thread/connection exhaustion and gives the dependency time to recover. Use it for external
providers, not for your own database unless you have a fallback.

A bulkhead isolates resources: separate connection pools/thread pools/queues per dependency or tenant
class, so one slow dependency cannot consume everything. Examples: a dedicated pool for reporting,
a separate worker queue for image processing, a per-tenant concurrency semaphore.

## Graceful degradation

Define what still works when a dependency is down:

| Dependency down | Degrade |
|---|---|
| Recommendation service | Show cached/popular items |
| Search | Fall back to database `LIKE`/trigram for a limited query |
| Email provider | Queue and retry; show "email may be delayed" |
| Payment provider | Stop checkout, keep browsing; clear status page |
| Realtime | Fall back to polling; show "live updates paused" |
| Rate-limit store | Local fallback with conservative limits |

Never silently return stale data without a timestamp/flag; clients need to know.

## Load shedding

When overloaded, reject early and cheaply rather than timing out everywhere. Prioritize:

1. Health checks and auth.
2. Reads for active sessions.
3. Writes with idempotency keys.
4. Background/batch work (shed first).

Return `503` with `Retry-After` and a problem code; do not accept work you cannot finish. Kubernetes
readiness should fail when the service cannot serve, but liveness should not flap on dependency
outages.

## Testing resilience

- Unit-test the token bucket with a fake clock: burst, refill, boundary, capacity, retryAfter.
- E2E-test 429 headers and that a new window recovers.
- Test retries with a flaky dependency; assert attempts and jitter bounds.
- Test timeouts with a slow dependency; assert the caller returns within budget.
- Chaos-test dependency failure (kill Redis/DB/external mock) and verify degraded mode.
- Load-test with k6/Gatling; measure p50/p95/p99, error rate and saturation, not just RPS.
- Verify that one tenant cannot starve another (per-tenant limits/concurrency).

The reference suite has 5 token-bucket unit tests and 4 rate-limit e2e tests, all passing.

## Anti-patterns

| Anti-pattern | Consequence | Fix |
|---|---|---|
| Limit only by IP | NAT groups users; spoofed headers bypass | IP + subject + tenant keys |
| No `Retry-After` | Clients retry immediately | Return retry hint |
| Retry all errors | Amplifies 4xx and outages | Retry transient/idempotent only |
| Unlimited retries | Thread/connection exhaustion | Budget + circuit breaker |
| Timeout longer than caller | Cascading latency | Deadline propagation |
| In-memory limiter with replicas | Limit × N | Redis/atomic limiter |
| Fail-open without logging | Silent abuse | Log/metrics + explicit policy |
| 429 for plan quota | Confusing client behavior | 402/403 with quota code |

Next: [11-api-versioning](11-api-versioning.md).
