# SaaS backend reference service (NestJS 12 + Keycloak)

A small, runnable reference for the backend patterns in this pack. It is deliberately narrow:
tenant-scoped orders, a default-deny policy engine, JWKS token verification, rate limiting,
idempotent writes and a transactional outbox. It is not a production product; it is the executable
proof behind the guidance.

## Verified environment

| Item | Version |
|---|---|
| Node.js | 22.x / 24.x (ESM) |
| NestJS | 12.6.3 |
| TypeScript | 5.9 |
| Vitest + SWC | 3.2 / 1.16 |
| Keycloak | 26.8.2 (dev mode, disposable realm) |
| Tests | **55 passing** in 8 files (3.8 s), `npm run build` clean, `npm audit --omit=dev` 0 vulnerabilities |

Evidence: `evidence/vitest.txt`, `evidence/build.txt`, `evidence/npm-audit.json`. Runtime Keycloak
and Nest integration evidence lives in the skill at
`assets/backend/keycloak/runtime-evidence.json`.

## Run it

```bash
npm ci
npm run build
PORT=3100 \
OIDC_ISSUER=http://localhost:8081/realms/saas-reference \
OIDC_AUDIENCE=saas-api \
OIDC_JWKS_URL=http://localhost:8081/realms/saas-reference/protocol/openid-connect/certs \
node dist/main.js
```

Provision the realm first with `assets/backend/keycloak/setup_realm.py` (test credentials only).
The service refuses to start without an issuer/audience/JWKS URL.

## Endpoints

| Method | Path | Policy | Notes |
|---|---|---|---|
| GET | `/health/live` | public | process liveness |
| GET | `/health/ready` | public | dependency readiness hook |
| GET | `/v1/orders` | `orders:read` | tenant from `X-Tenant-Id`, must equal token `tenant_id` |
| POST | `/v1/orders` | `orders:write` | requires `Idempotency-Key`; replayed responses are identical |
| GET | `/v1/orders/:id` | `orders:read` | 404 for another tenant's id |
| DELETE | `/v1/orders/:id` | `orders:delete` | tenant-admin only |
| GET | `/v1/admin/outbox` | `outbox:read` | tenant-admin only; shows relay/dead-letter state |
| GET | `/v1/openapi.json` | public | OpenAPI 3.0 contract generated at runtime |

Errors are RFC 9457 `application/problem+json` with a `traceId` matching `X-Request-Id`.
Rate-limited responses carry `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`
and `Retry-After`.

## Security decisions worth copying

- **Strict JWT verification** (`src/auth/jose-token.verifier.ts`): issuer and audience are required;
  only asymmetric algorithms are accepted; the key is selected by `kid` from JWKS with a cache;
  clock tolerance is explicit; `azp` is not trusted for tenancy.
- **Tenant claim is authoritative**: the `X-Tenant-Id` header is only a routing hint. A mismatch is
  a 403 before any repository call (`src/tenancy/tenant.guard.ts`). The tenant context is propagated
  with `AsyncLocalStorage` and does not leak between concurrent requests.
- **Default deny** (`src/authz/policy-engine.ts`): unknown permissions and missing roles are denied;
  role checks are tenant-scoped; ownership is checked in the policy, not only in the controller.
- **Idempotency** (`src/idempotency/`): key + tenant + subject + route are part of the fingerprint;
  a different payload for the same key is a 409; concurrent duplicates share one in-flight result.
- **Outbox** (`src/orders/outbox.ts`): domain write and event insert share one transaction; the relay
  is at-least-once with bounded retries and a dead-letter state; consumers must be idempotent.
- **Rate limits** (`src/rate-limit/`): per-IP coarse protection plus per-tenant/subject/route token
  buckets, separate read/write budgets, standard headers and 429. The in-memory store is a reference
  only; use Redis for multiple replicas.
- **Errors** never include stack traces or token contents. Request IDs are generated or validated.

## Deliberate simplifications (documented, not hidden)

The order repository is in-memory, so restart loses data. The outbox relay runs in-process. The
rate-limit store is per-process. There is no database migration, no Kafka, no Redis, no mTLS and no
Kubernetes manifest. Those are production concerns covered by the blueprints; the point here is the
contract and the security boundary, not infrastructure theatre.
