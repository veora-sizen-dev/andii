# 11 · API versioning: a promise with an expiry date

## Version the contract, not every deployment

A version is a compatibility promise. Deploying new code is not a version bump. Additive changes
(new optional field, new endpoint, new enum value clients can ignore) usually do not need a new
version. Breaking changes do:

- Removing/renaming a field or endpoint.
- Changing a type, format, unit or nullability.
- Changing status codes or error codes clients branch on.
- Making an optional request field required.
- Changing authentication/authorization semantics.
- Changing pagination/sorting defaults in a way that breaks clients.

## Versioning strategies

| Strategy | Example | Pros | Cons | Best for |
|---|---|---|---|---|
| URI path | `/v1/orders` | Obvious, cacheable, easy routing/logs | URL churn; version in every link | Public REST APIs, mobile |
| Custom header | `X-API-Version: 2026-12-12` | Clean URLs; can default | Easy to forget; proxies/caches may ignore | Internal/partner APIs |
| Media type | `Accept: application/vnd.example.v2+json` | REST-purist; content negotiation | Harder for mobile/debugging | Hypermedia/enterprise |
| Query param | `?version=2` | Easy to test | Pollutes cache keys; easy to omit | Prototypes only |
| No version, additive only | Field-level evolution | Simple | Cannot make breaking changes safely | GraphQL/event streams with deprecation |

NestJS supports URI, header, media type and custom versioning (`VersioningType` in
`packages/common/enums/version-type.enum.ts`, `enableVersioning` in `packages/core/nest-application.ts`).
The reference uses URI versioning (`/v1`) because it is visible in logs, mobile traffic and API
gateways.

```ts
app.enableVersioning({ type: VersioningType.URI, defaultVersion: '1' });

@Controller({ path: 'orders', version: '1' })
export class OrdersController {}
```

## Support policy

Write it down:

| Version | Status | Support |
|---|---|---|
| v1 | Current | Full support, security fixes |
| v0 | Deprecated | 6–12 months, migration guide, `Deprecation`/`Sunset` headers |
| v2 (next) | Preview | Opt-in, may change |

Rules:

- Support at least the current and previous major version for mobile, because users delay updates.
- Announce deprecation at least 6–12 months before sunset; provide a migration guide and a way to
  detect usage (per-version metrics).
- Send `Deprecation: true` and `Sunset: <HTTP-date>` headers on deprecated responses; link to the
  migration guide in `Link`.
- Keep security fixes for deprecated versions even if features are frozen.
- Do not run more than 2–3 major versions; each is a test/maintenance surface.

```http
HTTP/1.1 200 OK
Deprecation: true
Sunset: Wed, 31 Dec 2026 23:59:59 GMT
Link: <https://docs.example.com/migrate/v1-to-v2>; rel="deprecation"
```

## Mobile client negotiation

Android apps cannot be forced to update. Use:

- A server-driven **minimum supported version** check at startup; return a clear upgrade message for
  versions that cannot be supported safely.
- Feature flags/capabilities rather than version checks for behavior; the server can enable a feature
  per app version/tenant.
- Graceful degradation: old clients get a compatible subset, not a broken screen.
- Force-update only for security or a hard breaking change; make it a product decision with store
  review timelines.
- Log the app version/build in a header (`X-Client-Version`) for diagnostics; do not use it as a
  security boundary.

## Schema evolution

- Add fields as optional with sensible defaults; clients must ignore unknown fields.
- Never reuse a field name with a different meaning; add a new field and deprecate the old one.
- Enums: adding a value is breaking for exhaustive clients; document "unknown enum" handling or use
  strings with a fallback.
- Dates/times: ISO 8601 UTC with offset; do not switch between seconds/milliseconds.
- Money: integer minor units + ISO 4217 currency; never floats.
- IDs: opaque strings; do not expose sequential integers.
- Pagination: keep the same cursor semantics within a major version; changing from offset to cursor
  is a new endpoint/version.

## GraphQL and event versioning

GraphQL favors additive evolution: deprecate fields with `@deprecated`, keep resolvers for a
deprecation window, and use persisted queries to control the client surface. Breaking changes still
need a new field/type or a versioned schema.

Events are contracts too: `schemaVersion` in the envelope, backward-compatible fields, consumers
support N and N-1, and a schema registry if multiple teams produce/consume. Never change the meaning
of an existing field; add a new one.

## Contract tests

- Snapshot the OpenAPI document and diff it in CI; fail on accidental breaking changes (use
  `oasdiff` or a custom checker).
- Test that every supported version still passes its e2e suite.
- Test old client fixtures against the current server (recorded requests/responses).
- Lint OpenAPI: operation IDs, error responses, security, version prefix
  (`scripts/backend/openapi_lint.py`).

## Anti-patterns

| Anti-pattern | Consequence | Fix |
|---|---|---|
| Version in every URL but no support policy | v1–v9 rot | Current + previous only |
| Breaking change in a patch | Old apps crash | Contract tests + version bump |
| Version header ignored by CDN | Wrong cached response | `Vary` on the header; test cache |
| `X-Client-Version` used for authz | Spoofable | Server-side policy, not client claims |
| Deprecation without telemetry | No idea who uses v1 | Per-version metrics + client version |
| GraphQL "versionless" with breaking changes | Silent client breakage | Deprecation + schema checks |

Next: [12-scalability-deployment](12-scalability-deployment.md).
