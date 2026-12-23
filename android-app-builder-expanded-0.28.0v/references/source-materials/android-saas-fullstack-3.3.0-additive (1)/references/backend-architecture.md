# Backend Architecture Guide (additive extension)

**Purpose.** Choose and secure the server side of an Android SaaS app without assuming that the Android client is a trusted execution environment. This guide supplements `backend.md` (the ecosystem catalog) and `database.md` (database catalog); it does not replace either. Research baseline: four official repositories inspected on 2026-12-11, with commit-pinned evidence and limits in `backend-repository-evidence.md`.

## 1. Select the shape before the vendor

| Need / constraint | Candidate shape | Strong fit | Watch-outs |
|---|---|---|---|
| Small team, conventional CRUD, SQL, low ops burden | Managed BaaS (Supabase or Appwrite) | Hosted database/auth/storage/functions/realtime building blocks; quick mobile integration | Validate client SDK maturity, region/data residency, backup/restore, quotas, support, export/migration, RLS/policy ergonomics, and managed-plan terms. The mobile app must never receive an administrative/service-role secret. |
| Custom domain logic, workflows, provider integrations, strict API contract | Application backend (e.g. NestJS) + selected database/IdP/storage/queue | Clear domain/application boundaries, typed request validation, explicit policy and deployment control | Framework is not a BaaS. You own lifecycle, secrets, migrations, HA, telemetry, abuse controls, backups, patching and incident response. |
| Enterprise identity, federation, SSO, centralized user lifecycle | External identity provider (e.g. Keycloak) + app API/data services | OIDC/SAML federation, identity administration and coarse realm/client roles | An IdP does not supply the application's CRUD, tenant row filters, file storage, realtime events or generic API throttling. |
| High compliance / strict isolation | Dedicated database/schema/cluster per tenant, or isolated service stack | Stronger blast-radius and noisy-neighbor boundaries | Higher cost and operational complexity; automate provisioning, migrations, backups, key rotation, observability and offboarding. Validate isolation claims with threat modeling and tests. |

Treat those as roles, not a ranking: Supabase/Appwrite (BaaS), NestJS (application framework), and Keycloak (identity and access-management server) solve different layers and can be composed. Choose based on data control, skills, operating budget, tenant isolation requirements, offline sync, service quotas, deployment ownership and exit strategy. Avoid adopting every component merely because it exists.

### Decision sequence

1. Record sensitive data classes, retention/residency, expected tenants/users/traffic, offline needs, recovery objectives and required integrations.
2. Decide who owns user identity: BaaS-managed identity, external OIDC provider, or backend-managed auth. Identify the issuer/audience and which server validates the access token.
3. Select tenancy isolation (shared tables with enforced tenant key; schema/database per tenant; or service/cluster per tenant). State the threat model, not only the cost model.
4. Select REST as a strong default for command/resource-oriented mobile APIs. Select GraphQL only when flexible nested reads materially help clients and query depth/complexity, persisted operations, authorization, caching and versioning are controlled.
5. Map asynchronous work to a durable queue/outbox and realtime delivery to an explicit event/channel authorization model. Do not make a mobile request depend on an unbounded background job.
6. Compare service limits, scaling model, regionality, backups, migration, cost and release support using current official docs. Repository inspection is not a performance benchmark or current service-availability guarantee.
7. Document the selected option and fallback in `project-profile.yaml`; record rejected options and the reason.

## 2. Reference architecture and trust boundaries

```text
Android app (public client; no secrets)
  ├─ system browser OIDC + PKCE (where federated login is chosen)
  ├─ encrypted, short-lived session material; offline cache is not authority
  └─ HTTPS API / BaaS SDK ──> gateway / API middleware
                                 ├─ token validation: signature, issuer, audience, expiry, nonce/state as applicable
                                 ├─ identity -> organization membership -> role/policy decision
                                 ├─ input/schema validation, request size, abuse/rate limit, correlation ID
                                 └─ domain service -> tenant-scoped repository -> database/RLS
                                                    ├─ object storage (private by default; signed URL)
                                                    ├─ durable queue/outbox -> idempotent worker
                                                    └─ authorized realtime event (minimal payload)
```

Every service boundary must validate the caller or a cryptographically protected service identity. Never trust a tenant ID, role, resource owner, price, entitlement, callback URL, file path, or policy flag solely because the client sent it. Treat cached data, push notifications, analytics, and websocket subscriptions as disclosure surfaces. The API must return only fields the current principal is entitled to see.

## 3. API contract defaults

- Define OpenAPI for REST (or an equivalent explicit GraphQL schema); include auth requirements, validation constraints, stable error shape, pagination, ordering, idempotency and deprecation/version policy.
- Validate DTO/input before domain execution; allowlist writable fields; bound body/file/query sizes and page limits. Avoid mass assignment and unrestricted object graphs.
- Separate authentication (who is this?) from authorization (may this principal perform this action on this object in this tenant now?). Apply object-level checks in service/repository boundaries as well as route guards where useful.
- Return generic authentication failures without account enumeration. Redact tokens, secrets, passwords, personal data and signed URLs from logs and traces.
- Apply per-route and per-identity limits; combine IP/device/account/tenant dimensions where abuse requires, and use shared storage in horizontally scaled deployments. Configure trusted proxy ranges deliberately. Add stronger limits to login, reset, invite, export and expensive queries.
- For GraphQL, enforce resolver-level/object-level authorization, depth/complexity and cost limits, pagination, timeouts, persisted query policy where suitable, and avoid introspection policy being the only security control.
- For callbacks/webhooks, verify signature over raw body, timestamp/replay window, idempotency key and event identity; enqueue after durable acceptance, process retries idempotently, and acknowledge only after safe persistence.

## 4. Identity, OAuth2/OIDC, and RBAC

For native Android federated sign-in, model the app as a **public client**: Authorization Code + PKCE via the system browser, registered redirect URIs, HTTPS, state/nonce validation as relevant, no embedded client secret, no implicit flow. Keep API access tokens short-lived. Design refresh-token rotation/revocation and logout based on the selected IdP; store secrets/tokens using platform-protected storage and threat-model backups/rooted devices. Token handling details vary by SDK/provider: use current official native-client guidance.

Backend token acceptance must verify trusted issuer, intended audience, signature against issuer keys (including safe key rotation), expiry/not-before and relevant nonce/state at the correct flow boundary. Do not accept an ID token where an API access token is required. Do not decode a JWT and treat its unverified claims as authorization.

Use roles for coarse capability grouping, scopes for delegated/API permissions, and resource policies for object-level rules. A role alone rarely establishes organization membership or ownership. Define a policy table such as `(principal, tenant, resource, action, conditions)` and test allow and deny paths, including changed membership, suspended users and stale claims. Prefer backend/database truth for high-risk or quickly revocable membership over long-lived client claims.

## 5. Multi-tenancy: invariant and choices

**Invariant:** every query, update, delete, storage operation, queue job, cache lookup, export, realtime subscription and audit record is scoped to a tenant derived from verified identity and current membership—not a caller-provided header/body value alone.

- Shared tables: include non-null `tenant_id`, enforce tenant membership and unique keys with tenant dimension, add tenant-leading indexes where warranted, use database RLS as defense in depth, and include tenant predicates in service-layer queries. Ensure updates cannot change tenant ownership (`WITH CHECK`/equivalent).
- Schema/database per tenant: centralize tenant-to-resource routing; prevent cross-tenant connection/pool reuse; provision and migrate idempotently; monitor fleet skew and failed migrations.
- Dedicated service/cluster: reserve for legal/security/blast-radius needs, and automate lifecycle, capacity, patching, backup and restore.
- Shared infrastructure: tenant-scope cache keys, object-storage paths and authorization, queue payloads, audit events, exports, realtime topics, and idempotency keys. Avoid enumeration-prone IDs; that is not a substitute for access checks.
- Add negative tests that authenticate as tenant A and attempt read/list/search/mutate/delete/download/subscribe/export against tenant B; assert denial and no side effect. Repeat across role changes, pagination, bulk endpoints and background jobs.

BaaS-specific cautions: a platform project is not necessarily an application customer tenant. Supabase RLS can enforce policies when correctly enabled and designed; enabling RLS without complete policies/grants may break access or expose data through alternate paths. Appwrite's project context likewise does not define every app's organization membership model. Verify the product's current authorization and key boundaries in its docs.

## 6. Realtime, server-side functions, and storage

Realtime is a separate authorization surface. Authenticate connection establishment; bind tenant/membership context; authorize each channel and event; handle revocation/expiry; filter fields; rate-limit subscriptions and fanout; avoid sensitive data in topics; test cross-tenant subscribe and reconnect behavior. Use durable event/outbox patterns when missing a transient broadcast would violate a business invariant.

Run trusted provider calls, signing, billing validation, secret-bearing workflows and privileged database operations server-side (BaaS function or application service). Validate inputs, cap execution time/memory, apply outbound network/SSRF controls, redact logs and use least-privilege service identity. Separate product functions from client-side convenience code.

Default files to private. Validate size and content/signature, generate opaque object keys, scan where risk warrants, enforce tenant/object authorization, use short-lived scoped signed URLs, and prevent public URL leakage in telemetry. Storage policy enforcement is not replaced by a screen-level permission.

## 7. Scalability, deployment and operations

Design stateless API instances where practical; externalize session, rate-limit, queue and coordination state; use connection pools sized against database limits; set request/query timeouts and backpressure; put expensive work on queues; add bounded retries with jitter, idempotency and dead-letter handling. Scale only after measuring latency, saturation, queue age, DB connections, error rate and cost. Avoid unbounded fanout, N+1 queries, unbounded GraphQL requests and per-request tenant provisioning.

Ship infrastructure as reviewed configuration; use TLS, private service networks, least-privilege IAM, secret manager, non-root containers, pinned/reviewed images, vulnerability/dependency updates, health/readiness checks, structured logs/traces/metrics, alerting, tested backups/restores, migration rollback strategy and incident runbooks. Secure self-hosting adds responsibility; Docker socket access, public admin endpoints and default credentials are high-risk. Do not publish until deployment/credential actions are separately authorized.

## 8. Reference implementation recipes

See `backend-implementation-recipes.md` for executable-shaped REST/NestJS, Supabase RLS, OIDC/Keycloak integration, file upload, rate-limit and async/realtime patterns. Examples are schematic and require adaptation and tests; no credentials or real external infrastructure are used in this skill.

## 9. Specialist workflow

See `backend-specialist-workflows.md` for a composable backend architect → backend-data → security-reviewer → testing-release sequence, contracts, handoff evidence and denial-focused test plan. Preserve existing route identifiers; use `backend-data` as the primary backend route and add security review for auth, tenancy, storage, webhook, realtime or privileged data changes.

## Evidence and provenance

See `backend-repository-evidence.md` for repository URLs, commit IDs, files/docs examined, applicable modules, precise use status, licensing/dependency observations and limitations. Only repository patterns actually supported by inspected evidence are attributed. Do not copy source code into this guide; translate patterns and link to commit-pinned upstream references. Re-check official docs and current release notes before choosing versions or claiming feature availability.
