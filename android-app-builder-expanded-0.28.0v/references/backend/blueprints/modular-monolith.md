# Blueprint — NestJS modular monolith + PostgreSQL + Keycloak

## When to use

- Custom domain rules, workflows or authorization are the product.
- A relational model with reporting/joins is central.
- The team is comfortable with TypeScript/Node and PostgreSQL operations.
- You need one deployable unit now, with module boundaries that can become services later.

Avoid if a BaaS covers 90% of the product and the team has no Node/Postgres operations capacity.

## Topology

```text
Android app
   │ HTTPS/JSON, Bearer JWT
   ▼
Ingress/WAF/TLS ──▶ API (NestJS, 2+ replicas, stateless)
                      ├─ JwtAuthGuard (JWKS, iss/aud/alg)
                      ├─ TenantGuard (claim vs header)
                      ├─ PolicyGuard (default deny)
                      ├─ RateLimit guards (IP + tenant/subject)
                      ├─ OrdersModule ──▶ PostgreSQL (RLS, outbox)
                      └─ Outbox relay ──▶ queue/topic ──▶ consumers
Keycloak ── OIDC/JWKS ──▶ API
PostgreSQL ── PITR/backups
Redis ── rate limits/idempotency/cache (production replacement)
```

## Components

| Component | Responsibility | Reference |
|---|---|---|
| API | HTTP, auth, tenancy, policy, validation, idempotency | `assets/backend/reference-service/` |
| PostgreSQL | System of record, RLS, outbox, idempotency (optional) | `assets/backend/reference-sql/schema.sql` |
| Keycloak | Login, MFA/federation, realm roles, tenant claim | `assets/backend/keycloak/setup_realm.py` |
| Redis | Distributed rate limits/idempotency/cache | Documented; not run |
| Queue/topic | Durable events/consumers | Blueprint; outbox relay reference |
| Object storage | Files, presigned URLs | `09-storage.md` |

## Request path

1. TLS terminates at ingress; forward only trusted headers; set request size/time limits.
2. Request ID middleware accepts/generates a trace ID.
3. JWT verifier checks signature, issuer, audience, expiry, algorithm; maps claims.
4. Tenant guard requires `X-Tenant-Id` to equal `tenant_id`; binds AsyncLocalStorage.
5. Policy guard denies missing/unknown permissions; service checks resource ownership.
6. Rate-limit guards apply IP and tenant/subject budgets; headers/429.
7. Controller validates DTO; service executes one transaction (state + outbox).
8. Response is a DTO/problem+json; logs include trace/tenant hash, no secrets.

## Data

- Every tenant-owned table: `tenant_id NOT NULL`, composite indexes, RLS `FORCE`.
- Session variables `app.tenant_id`/`app.user_id` set per transaction.
- Outbox table + relay with `FOR UPDATE SKIP LOCKED`, retries, DLQ.
- Migrations expand/contract; runtime role has no DDL.

## Deployment

- Container: multi-stage, non-root, read-only FS, healthcheck (Dockerfile template not built here).
- 2+ replicas behind a load balancer; readiness checks DB/migrations.
- Graceful shutdown drain > longest request.
- Keycloak: `start` with external Postgres, TLS/proxy, backups; not `start-dev`.
- Redis/queue managed or HA; do not use in-memory stores across replicas.

## Trade-offs

| Choice | Benefit | Cost |
|---|---|---|
| Single deployable | Simple ops/debugging | Coarse scaling; one release train |
| PostgreSQL RLS | Defence in depth | Policy complexity/perf tuning |
| Keycloak | Standards/MFA/federation | JVM/DB/cache operations |
| NestJS | Explicit modules/DI/testability | ESM/DI learning curve; you own auth wiring |
| Outbox | No dual-write gap | Relay/consumer idempotency work |

## Production checklist

- [ ] JWT verifier rejects wrong key/issuer/audience/alg/expiry (tests).
- [ ] Tenant header mismatch 403; missing claim 401; no fallback tenant.
- [ ] Every route has a permission; public routes explicit.
- [ ] RLS forced; tests run as app role; cross-tenant read/write/delete blocked.
- [ ] Idempotency key required on unsafe writes; payload conflict 409.
- [ ] Outbox relay retries/DLQ; consumers idempotent.
- [ ] Rate limits distributed; headers/429; per-tenant fairness.
- [ ] OpenAPI linted; problem+json stable.
- [ ] Backups/PITR/restore tested; migrations tested on snapshot.
- [ ] Dashboards/alerts/SLOs; graceful shutdown; secrets managed.
