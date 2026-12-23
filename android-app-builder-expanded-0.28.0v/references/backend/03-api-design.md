# 03 · API design: contracts that survive mobile clients

## Design for the client you cannot redeploy

An Android app is a long-lived client. Users delay updates, OEMs ship old versions, and a broken
contract can strand installs for months. Treat the API as a product with a compatibility promise,
not as a thin wrapper over the database.

Three rules carry most of the weight:

1. **Resources are nouns, actions are HTTP methods.** `/v1/orders/{id}` with `GET`, `PATCH`,
   `DELETE`; avoid `/getOrder` and `/createOrder`.
2. **The server owns representations.** Do not return a raw ORM row. Return a stable DTO with
   explicit fields, nullability and examples.
3. **Errors are part of the contract.** Every error uses the same media type and shape, and clients
   can branch on a stable `code` without parsing prose.

## Resource and URL conventions

| Concern | Convention | Example |
|---|---|---|
| Version | URI prefix for public APIs | `/v1/orders` |
| Collection | Plural noun | `/v1/orders` |
| Item | Collection + opaque ID | `/v1/orders/{orderId}` |
| Sub-resource | Parent scoped | `/v1/orders/{orderId}/items` |
| Action that is not CRUD | Sub-resource verb with POST | `/v1/orders/{orderId}/cancel` |
| Filtering | Query parameters, documented allow-list | `?status=pending&createdAfter=…` |
| Sorting | `sort=-createdAt` or `sort=createdAt` | Document allowed fields |
| Pagination | Cursor for large/stable sets; offset for admin tables | `?limit=50&cursor=…` |
| Idempotency | Header on unsafe methods | `Idempotency-Key: <uuid>` |
| Concurrency | `ETag` + `If-Match` | `412 Precondition Failed` on stale write |
| Partial update | `PATCH` with JSON Merge Patch or explicit fields | Never treat missing as null by accident |

Do not put tenant IDs in the path as the only isolation mechanism. A path tenant is a routing hint;
the verified token claim remains authoritative. The reference service accepts `X-Tenant-Id` only to
detect a mismatch and returns `403 tenant_mismatch`; it never uses the header to choose data.

## Status codes that mean something

| Code | Use | Do not use for |
|---|---|---|
| 200 | Read/update success with a body | Create (use 201) |
| 201 | Resource created; include `Location` | Async work that has not completed |
| 202 | Accepted for async processing; return a job resource | Work that already finished |
| 204 | Success with no body (DELETE, some PUT) | A response the client needs |
| 400 | Malformed syntax, invalid query, validation failure | Auth failure |
| 401 | Missing/invalid credentials | Permission denial |
| 403 | Authenticated but not allowed (tenant mismatch, role, ownership) | Missing token |
| 404 | Resource does not exist **or is invisible to this tenant** | Leaking existence across tenants |
| 409 | Conflict: duplicate unique key, idempotency payload mismatch, state transition | Validation error |
| 412 | `If-Match` precondition failed | Generic conflict |
| 422 | Semantically valid but business-rule violation (optional; be consistent) | Malformed JSON |
| 429 | Rate limit exceeded; include `Retry-After` | Quota exhausted for billing (use 402/403 with code) |
| 500 | Unexpected server fault; no internals | Expected validation |
| 503 | Dependency unavailable or shutting down; include `Retry-After` | Permanent failure |

Return `404` rather than `403` for another tenant's resource when existence itself is sensitive.
The reference service's repository returns `null` for an invisible ID and the controller maps it to
`404`, while a tenant-header mismatch is an explicit `403` before any lookup.

## Error contract: RFC 9457 problem details

Use `application/problem+json` with the standard members plus stable extensions:

```json
{
  "type": "https://errors.example.com/tenant_mismatch",
  "title": "Forbidden",
  "status": 403,
  "detail": "The requested tenant does not match the token tenant.",
  "instance": "/v1/orders",
  "code": "tenant_mismatch",
  "traceId": "e99164d0-b75c-47ef-b28e-6a80675af8d5"
}
```

Rules:

- `type` is a stable URI; it can be a documentation page.
- `title` is short and human-readable; `detail` explains this occurrence without secrets.
- `code` is the machine-readable branch point; keep it stable across versions.
- `traceId` matches `X-Request-Id` and the server log.
- Validation errors may add an `errors` array of `{field, code, message}`; never echo the whole
  request body.
- Do not include stack traces, SQL, token contents, internal hostnames or user PII.

The reference implementation is `src/common/problem.ts`; the Nest exception filter maps
`ProblemError` and unknown errors to the same shape.

## Pagination

**Offset pagination** is simple and fine for admin tables with small, stable data:

```http
GET /v1/orders?limit=20&offset=40
```

Return `{items, total, limit, offset}`. It degrades on large tables and can skip/duplicate rows when
data changes between pages.

**Cursor pagination** is the default for mobile feeds and large tables:

```http
GET /v1/orders?limit=50&cursor=eyJjcmVhdGVkQXQiOiIyMDI2LTEyLTEyVDEwOjAwOjAwWiIsImlkIjoi...
```

The cursor is opaque, signed or encrypted if it contains sensitive values, and encodes a stable sort
key `(createdAt, id)`. Query with a strict tuple comparison:

```sql
WHERE tenant_id = $1
  AND (created_at, id) < ($2, $3)
ORDER BY created_at DESC, id DESC
LIMIT $4
```

Always cap `limit` (the reference service caps at 100). Return `nextCursor` only when another page
exists. Do not expose database IDs as cursors unless they are opaque and stable.

## Idempotency for unsafe requests

Mobile networks retry. A create endpoint without an idempotency contract will create duplicates.
The reference implementation (`src/idempotency/`) uses:

- A required `Idempotency-Key` header on `POST` (UUID or high-entropy string, length-bounded).
- A fingerprint of tenant, subject, method, route and canonical request body.
- A stored response with a TTL (24 hours by default) and a bounded entry count.
- `409 idempotency_conflict` when the same key is reused with a different payload.
- In-flight deduplication so concurrent duplicates wait for one result instead of racing.

```http
POST /v1/orders
Authorization: Bearer <token>
X-Tenant-Id: tenant-a
Idempotency-Key: 6f1c2a9e-4b1d-4f0e-9a0e-2d7c1b8e5a31
Content-Type: application/json

{"currency":"USD","items":[{"sku":"demo","quantity":1,"unitAmountCents":700}]}
```

The first request returns `201`; a replay returns the same body and status. A different body with the
same key returns `409`. Production stores belong in Redis/Postgres with atomic `SET NX` or a unique
constraint, not in process memory.

## Concurrency and conditional requests

For updates that can conflict, return an `ETag` (strong or weak) and require `If-Match`:

```http
GET /v1/orders/123
→ 200, ETag: "7"

PATCH /v1/orders/123
If-Match: "7"
→ 200, ETag: "8"

PATCH /v1/orders/123
If-Match: "7"
→ 412 Precondition Failed
```

This is optimistic concurrency: cheap, stateless and friendly to mobile. Pessimistic locks are for
short critical sections inside one database transaction, not for holding across HTTP requests.

## OpenAPI as an executable contract

Generate the spec from code (Nest Swagger or an equivalent) and lint it in CI. The reference service
exposes `/v1/openapi.json` and `scripts/backend/openapi_lint.py` checks:

- every operation has an `operationId` and a summary;
- every operation documents `401`, `403`, `429` and at least one success response;
- every path starts with a supported version;
- no operation uses a wildcard media type for JSON bodies;
- request bodies on unsafe methods declare an idempotency header where required;
- security schemes are declared and applied globally or per operation.

Contract tests (`test/api-contract.e2e.spec.ts`) assert the spec parses, paths exist and problem
responses match. Keep the spec in the repository; do not let it drift from the code.

## GraphQL: use it deliberately

GraphQL is a good fit when:

- Many client screens need different projections of the same graph, and over-fetching is measured.
- You can invest in query depth/complexity limits, persisted queries, authorization at field level
  and N+1 prevention (DataLoader).
- The team can own schema evolution and deprecation.

It is a poor fit when:

- The API is a small CRUD surface; REST is simpler to cache, rate-limit and debug.
- You cannot bound query cost; a single query can exhaust the database.
- File uploads and HTTP caching are central; REST/S3 presigned URLs are better.
- The gateway would just wrap one REST service; you add a query language without removing a hop.

If you use GraphQL, apply the same tenant and authorization rules at the resolver/service layer, not
only at the HTTP layer. Disable introspection in production if it leaks schema details, or protect it
with an admin role. Supabase's `pg_graphql` reflects Postgres permissions/RLS; that is convenient but
still needs query-cost controls at the edge.

## gRPC and internal APIs

Use gRPC for internal service-to-service calls when you need strict schemas, streaming or low
latency. It is a poor public contract for Android unless you control the client and the build
pipeline. Keep deadlines on every call, propagate request IDs and auth context, and do not expose
internal protobufs directly to mobile.

## Webhooks and callbacks

If you send webhooks:

- Sign the raw body with HMAC and include a timestamp; reject stale timestamps.
- Include an event ID and make the receiver idempotent.
- Retry with exponential backoff and a dead-letter queue; expose delivery logs.
- Do not put secrets in query strings; use headers.
- Treat the receiver as untrusted: validate URL schemes, block private IP ranges (SSRF), and use a
  dedicated egress proxy if users configure URLs.

## Android client contract

- Use `OkHttp`/`Retrofit` or Ktor with timeouts, retry only idempotent requests, and honor
  `Retry-After`.
- Persist the access token in EncryptedSharedPreferences/Keystore-backed storage; refresh tokens
  belong in the same protected store, never in logs.
- Send `Idempotency-Key` on create/retryable writes and keep it stable across retries of the same
  user action.
- Parse `application/problem+json` into a sealed error type; branch on `code`, show `title/detail`
  only when safe.
- Pin a certificate only with a rotation plan; otherwise rely on the platform trust store and
  network security config.
- Treat 401 as "refresh or re-login", 403 as "not allowed", 409 as "resolve conflict", 429 as
  "back off", 5xx as "retry with jitter if safe".

Next: [04-identity-oauth-oidc](04-identity-oauth-oidc.md) for who gets a token, and
[05-authorization](05-authorization-rbac-abac.md) for what the token may do.
