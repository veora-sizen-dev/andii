# 01 · Service architecture: modular monolith first, services when measured

## The default: a modular monolith

Most Android SaaS products do not need microservices on day one. They need a codebase whose modules
can become services later without a rewrite. NestJS is a good fit because its module system makes
the boundary explicit: a module declares what it imports, what it provides, what it exports and
which controllers it exposes (`packages/core/injector/module.ts`, `Module` class). The reference
service uses that boundary for `AuthModule`, `TenancyModule`, `RateLimitModule`, `IdempotencyModule`
and `OrdersModule`; each owns its guards, services and data access.

```text
Android app
    │ HTTPS / JSON (or GraphQL)
    ▼
API process (stateless)
    ├─ request ID → auth guard → tenant guard → policy guard → rate limit → controller
    ├─ domain module (orders, billing, catalog…)
    ├─ repository / unit of work
    └─ outbox table ──relay──▶ queue/topic ──▶ consumers
         │
         └─ PostgreSQL (system of record)
```

The process is stateless: no session affinity, no local disk that matters, no in-memory state that
cannot be rebuilt. That is what lets you run two replicas, deploy during the day and scale on CPU.
The reference service keeps orders in memory only to stay small; the blueprint replaces that
repository with PostgreSQL and keeps the same interface.

### Module rules that keep the monolith modular

| Rule | Why | Reference |
|---|---|---|
| A module exposes a service interface, not its repository | Callers cannot bypass invariants | `OrdersService` is injected; `OrdersRepository` is private |
| Cross-module calls go through the exported provider | Prevents a distributed monolith later | Nest `exports` in `OrdersModule` |
| Controllers do HTTP only | Validation, auth and mapping stay reusable | `OrdersController` delegates to `OrdersService` |
| Domain events are written in the same transaction as state | No dual-write gap | `src/orders/outbox.ts` |
| Configuration is injected, not read from `process.env` at call sites | Testability and one validation point | `src/config.ts`, `common/config.module.ts` |
| Guards are ordered deliberately | Auth before tenancy before policy before limits | `src/app.module.ts` provider order |

NestJS guard order is registration order. The reference service registers JWT auth first, then
tenant, then policy, then IP and subject rate limits. A rate-limit guard that runs before auth
cannot key on a subject; a tenant guard that runs before auth has no verified claim to compare.

## Request lifecycle contract

Every request follows the same path, and every failure has the same shape:

1. **Request ID** — accept a well-formed `X-Request-Id` or generate a UUID. Put it in logs and in the
   problem response. Reject control characters and overlong values.
2. **Authentication** — verify the JWT signature, issuer, audience, expiry and algorithm. Map claims
   to a `Principal` (subject, tenant, roles, scopes). Never trust a client-supplied user ID.
3. **Tenancy** — resolve the tenant from the verified claim. If a routing header is present it must
   match; mismatch is `403 tenant_mismatch`, not a silent fallback.
4. **Authorization** — default deny. Check permission, tenant-scoped role and resource ownership.
5. **Rate limit** — per-IP coarse limit before or after auth (to cover anonymous routes), then
   per-tenant/subject/route budget. Emit headers on every response, `Retry-After` on 429.
6. **Validation** — reject unknown fields where the client contract allows it; enforce length,
   range, enum and content-type. A 400 must not leak internals.
7. **Domain operation** — one transaction for state plus outbox. Return a representation, not the
   database row.
8. **Observability** — structured log with request ID, route, status, latency, tenant hash (not raw
   tenant PII), and no token or secret values.

## Synchronous vs asynchronous work

Use a synchronous call when the caller needs the answer to continue: login, read a page, create an
order and receive its ID. Use an event when the work is a reaction that can be retried: send email,
update a search index, notify another tenant, generate a thumbnail, start a workflow.

The **transactional outbox** is the default pattern for the second case. The domain write and the
event row commit in one database transaction; a relay publishes unpublished rows and marks them.
This avoids the classic dual-write bug where the database commits but the broker publish fails (or
vice versa). The reference implementation is `src/orders/outbox.ts`: at-least-once relay, bounded
attempts, dead-letter state, and a `notify()` hint after commit. The NestJS sample
`sample/37-outbox` demonstrates the same idea with `@nestjs/outbox`, Drizzle and PGlite.

Consumers must be idempotent because the relay is at-least-once. Give every event a stable `id`,
`type`, `occurredAt`, `tenantId`, `aggregateId` and `schemaVersion`; store processed IDs for a
window at least as long as the retry window. Do not rely on ordering across partitions; if order
matters, key by aggregate and process per aggregate serially.

### Saga vs process manager

A saga coordinates a multi-step business transaction with compensations. Use it when steps span
services or external providers and cannot share a database transaction (payment capture, inventory
reservation, provisioning). A process manager is the state machine that remembers where a saga is.
Do not call a simple database transaction a saga, and do not build a saga where an outbox plus an
idempotent consumer is enough.

## When to split into services

Split only when at least one is true and measurable:

- A module needs a different scaling profile (GPU inference, video transcoding, high-throughput
  ingest) that would waste resources in the API process.
- A module has a different availability or compliance boundary (PCI card data, PHI).
- A team owns a module end-to-end and the deployment cadence conflicts with the API.
- A module needs a different runtime/language with a clear interface.
- A failure domain must be isolated so it cannot take down login and reads.

Do not split because "microservices scale". A modular monolith with a stateless API, a read replica
and a queue scales a long way. Splitting adds network partitions, distributed tracing, schema
versioning, service discovery, retries, timeouts, auth between services and on-call surface.

If you do split, keep the contract explicit: OpenAPI or protobuf, a versioned event schema, a
service identity (mTLS or signed service tokens), deadlines on every call, and a bounded retry
budget. The API gateway authenticates external callers; internal services still authorize, because
a compromised service must not become a superuser.

## Appwrite and Supabase as architecture shortcuts

Appwrite's README describes a hybrid monolith/microservice design: REST, GraphQL, Realtime and
S3-compatible storage in front of Auth, Databases, Functions, Storage, Messaging and Sites, with
workers and a queue behind them. That is a legitimate architecture for a product that wants those
capabilities without building them. Supabase composes Postgres, PostgREST, GoTrue, Realtime,
Storage, pg_graphql and Envoy; the main repository is a platform monorepo, while the core services
live in separate repositories and images.

Both shorten the path to a working backend. Both also make a set of decisions for you: identity
model, permission model, migration story, query language, extension limits and upgrade cadence.
Read [02-baas-selection](02-baas-selection.md) before adopting one; do not put a custom NestJS
domain layer on top of a BaaS and then duplicate its auth, tenancy and storage.

## Anti-patterns

| Anti-pattern | Symptom | Fix |
|---|---|---|
| Distributed monolith | Every deploy requires all services; shared database across services | Merge modules or define real contracts and data ownership |
| Shared database as integration | One service reads another's tables | API/event contract; per-service schema |
| Dual write | DB commit succeeds, event publish fails | Transactional outbox |
| Chatty synchronous chain | p99 grows with each hop; retries amplify | Coarsen calls, cache, async where possible |
| In-memory rate limits across replicas | Limits multiply by replica count | Redis or gateway-level limiter |
| Auth in the controller only | New endpoint forgets the check | Global guard + default-deny policy |
| Tenant filter in one repository method | One missed `WHERE tenant_id` leaks data | Tenant-scoped repository base + RLS + tests |

## Reference implementation map

| Concern | File |
|---|---|
| App factory, URI versioning, OpenAPI | `assets/backend/reference-service/src/app.ts` |
| Guard order, modules | `assets/backend/reference-service/src/app.module.ts` |
| JWT verification | `src/auth/jose-token.verifier.ts` |
| Tenant context and guard | `src/tenancy/tenant-context.ts`, `src/tenancy/tenant.guard.ts` |
| Default-deny policy | `src/authz/policy-engine.ts`, `src/authz/policy.guard.ts` |
| Idempotency | `src/idempotency/idempotency.store.ts`, `interceptor.ts` |
| Outbox | `src/orders/outbox.ts` |
| Rate limits | `src/rate-limit/token-bucket.ts`, `rate-limit.guard.ts` |
| Problem errors | `src/common/problem.ts` |

Next: choose the platform in [02-baas-selection](02-baas-selection.md), then design the contract in
[03-api-design](03-api-design.md).
