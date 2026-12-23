# 02 · BaaS selection: Appwrite, Supabase, NestJS, Keycloak

## The question behind the question

"Which backend?" usually hides four separate decisions:

1. **System of record** — where the authoritative relational data lives.
2. **Identity provider** — who authenticates users, issues tokens and enforces MFA/federation.
3. **Application backend** — where domain rules, workflows and authorization live.
4. **Commodity services** — files, realtime, email, search, queues.

Appwrite and Supabase bundle all four to different degrees. NestJS is an application backend;
Keycloak is an identity provider. A sane architecture picks one owner per decision. A dangerous
architecture picks two owners for the same decision and hopes they stay consistent.

## Comparison at a glance

Scores are fit-for-purpose for a small-to-mid Android SaaS team, not a universal ranking. 5 = strong
default, 1 = poor fit. Evidence and caveats follow the table.

| Criterion | Appwrite | Supabase | NestJS + PostgreSQL | Keycloak |
|---|---:|---:|---:|---:|
| Time to first working backend | 5 | 5 | 2 | 3 |
| Relational modelling and complex queries | 2 | 5 | 5 | n/a |
| Custom domain workflows | 2 | 3 | 5 | n/a |
| Built-in auth | 4 | 4 | 1 (bring your own) | 5 |
| MFA, SSO, SAML, federation | 3 | 3 | 1 | 5 |
| Fine-grained authorization | 3 | 4 (RLS) | 5 (code + RLS) | 5 |
| Multi-tenant isolation | 3 (project/team) | 4 (RLS/schema) | 5 (designable) | 4 (realm/org) |
| Realtime | 4 | 4 | 3 (build it) | n/a |
| Serverless functions | 4 | 4 | 4 (workers) | n/a |
| Storage | 4 | 4 | 3 (S3 integration) | n/a |
| Operational simplicity | 4 (managed/self-host) | 3 (many services) | 3 (you own it) | 2 (JVM/DB/HA) |
| Escape hatch / portability | 2 | 4 (Postgres) | 5 | 4 (standards) |
| License | BSD-3-Clause | Apache-2.0 repo; packages mostly MIT | MIT | Apache-2.0 |

## Appwrite: unified BaaS, fastest mobile path

**What it is.** A self-hostable or cloud backend with Auth, Databases, Storage, Functions, Sites,
Messaging, Realtime and an MCP server. The README describes a hybrid monolith/microservice
architecture: REST/GraphQL/Realtime/S3 front ends, a security layer, product services, and a shared
executor/queue/cache layer over databases and workers.

**Patterns worth adopting even if you do not use Appwrite**

- Abuse limits are first-class: per-project, per-user, per-IP, per-route token buckets with
  `X-RateLimit-*` headers, `429`, and reserved failure hits so brute-force attempts consume budget
  (`app/controllers/shared/api.php`, `src/Appwrite/Abuse/Limit.php`).
- PKCE is implemented correctly: S256 only, verifier encrypted into the OAuth state because state is
  visible in redirects and browser history (`src/Appwrite/Auth/OAuth2/PKCE.php`).
- Files are encrypted with a per-file key wrapped by a versioned master key, with segmented
  encryption for large files (`src/Appwrite/Storage/Encryption.php`).
- Function callbacks are at-least-once and deduplicated under a per-deployment lock
  (`src/Appwrite/Platform/Modules/Functions/Workers/Jobs.php`).
- API versioning is URI-based (`/v1`) and the OpenAPI 3.0 spec is generated from code.

**Use Appwrite when**

- The product is mostly CRUD plus auth, files, realtime and a few functions.
- You want one SDK, one console and one permission model for Android and web.
- Self-hosting or a managed service both need to be options.
- The team is small and does not want to own Postgres operations, migrations and auth flows.

**Avoid Appwrite when**

- The domain needs complex joins, reporting, window functions, recursive queries or heavy SQL.
- You need an external policy engine with resource-level permissions beyond team/project roles.
- Per-tenant physical isolation or database-per-tenant is a hard requirement.
- PHP/Swoole operations, a custom extension or a non-trivial upgrade path is a problem.
- You would end up putting a second auth system in front of it "for enterprise".

**Android note.** Appwrite has an official Android SDK and a documented REST/Realtime surface. The
pack does not ship an Android client sample for Appwrite; the contract guidance in
[03-api-design](03-api-design.md) and the token rules in [04-identity](04-identity-oauth-oidc.md)
still apply.

## Supabase: Postgres-first BaaS

**What it is.** A Postgres development platform. The main repository is a platform monorepo
(Studio, CLI config, docs, Docker Compose); the core services are separate repositories/images:
GoTrue (auth), PostgREST, Realtime (Elixir), Storage, pg_graphql, postgres-meta and Edge Runtime.
Docker Compose pins the versions the project tested together (for example GoTrue v2.199.0, PostgREST
v14.18, Realtime v2.177.1, Storage API v1.98.7, Edge Runtime v1.79.2, PostgreSQL 17.6.1.136).

**Patterns worth adopting even if you do not use Supabase**

- RLS as the enforcement layer: enable RLS, grant table privileges, write per-operation policies with
  `USING` and `WITH CHECK`, and test through the real `anon`/`authenticated` roles.
- Performance discipline: index the columns policies filter on, wrap stable functions in `select`
  so Postgres can cache the initPlan, avoid joins in hot policies, and use a security-definer helper
  for membership checks.
- Realtime authorization: private channels are protected by RLS on `realtime.messages`; the policy
  query runs in a read-only transaction and is rolled back.
- Edge Functions verify JWTs by default (`verify_jwt`); a request without a valid token is rejected
  before user code runs.
- JWT claims are configurable (`GOTRUE_JWT_*`), including asymmetric keys/JWKS, audience, expiry and
  admin roles.

**Use Supabase when**

- The data is relational and SQL is a first-class part of the product.
- You want auth, REST/GraphQL, realtime, storage and edge functions on one Postgres core.
- RLS fits the authorization model, or you are willing to design and test it properly.
- You want a managed service with a self-host path and a large extension ecosystem.
- The Android client can use `supabase-kt`; the repository's Kotlin sample uses PKCE, Hilt and deep
  links (`examples/product-sample-supabase-kt`).

**Avoid Supabase when**

- The team will not own SQL performance, migrations, connection pooling and RLS review.
- The domain logic is workflow-heavy and would be forced into database functions or edge functions.
- Strict per-tenant physical isolation is required and schema/database-per-tenant is not planned.
- You need a custom authorization service with policy administration UI beyond RLS.
- The BaaS lock-in (SDK, auth, storage URLs) is unacceptable and a plain Postgres + NestJS design is
  a better fit.

**Android note.** `supabase-kt` is the community Kotlin SDK used by the official sample. It supports
GoTrue with `FlowType.PKCE`, PostgREST, Storage and Realtime. The sample's `SupabaseModule.kt`
configures the client with the project URL and publishable key; `DeepLinkHandlerActivity` handles the
OAuth callback. Never put a service-role key in an Android app.

## NestJS: application backend, not a BaaS

**What it is.** A TypeScript server framework with modules, dependency injection, guards,
interceptors, pipes, versioning, microservice transports and WebSocket gateways. It is MIT-licensed
and does not provide auth, a database, storage or an admin UI out of the box; those are packages or
your code.

**Use NestJS when**

- Domain rules, workflows and authorization are the product, not an afterthought.
- You need one codebase for REST, GraphQL, WebSockets and background consumers.
- You want explicit module boundaries that can become services later.
- The team is comfortable with Node/TypeScript operations and testing.

**Avoid NestJS when**

- The product is simple CRUD and a BaaS would remove months of undifferentiated work.
- The team has no Node/TypeScript operational experience and no plan to acquire it.
- You need a batteries-included identity server; pair NestJS with Keycloak instead of writing auth.

**Version and runtime facts.** NestJS 12.6.3 is ESM-first (`"type": "module"` in `@nestjs/core`), so
relative imports need `.js` extensions and the build must target `NodeNext`. Versioning supports URI,
header, media type and custom strategies. Transports include TCP, Redis, NATS, MQTT, gRPC, RabbitMQ
and Kafka. GraphQL is a separate first-party package/repository, not part of the core monorepo.

## Keycloak: identity and access management

**What it is.** An Apache-2.0 identity server with OIDC, OAuth2, SAML, identity brokering, user
federation, MFA/WebAuthn/passkeys, organizations and authorization services. A realm is the
configuration and tenant boundary; organizations model B2B tenants inside a realm. Authorization
services provide 13 policy provider types (role, user, client, group, time, aggregate, JavaScript,
regex, resource, scope, UMA, client-scope).

**Use Keycloak when**

- Enterprise SSO, SAML, OIDC brokering, MFA or passkeys are requirements.
- You need central user federation (LDAP/AD) and fine-grained authorization administration.
- Multiple applications must share one identity and role model.
- You can operate a JVM service, a database and a cache, or pay for a managed offering.

**Avoid Keycloak when**

- A small consumer app only needs email/password and a few roles; the operational overhead is real.
- You need an API gateway, rate limiter or serverless runtime; Keycloak is none of those.
- You plan realm-per-tenant for thousands of tenants without load testing the realm count and admin
  plane.
- You cannot staff JVM tuning, upgrades, database backups and HA.

**Hardening defaults.** Use short access-token lifetimes (5–15 minutes), refresh-token rotation,
PKCE S256 for public clients, no direct grants in production, brute-force protection, TLS everywhere,
audience mappers per API, and a `tenant_id` protocol mapper backed by a managed user attribute. The
reference realm enables brute-force protection and uses a 300-second access token.

## Composition rules

| Combination | Verdict | Reason |
|---|---|---|
| Supabase + Keycloak | **Conditional** | Supabase Auth can use Keycloak as an external OIDC provider, but Supabase still issues its own JWTs. Only for a specific SSO requirement; expect two identity layers and test claim mapping end to end. |
| Appwrite + Keycloak | **Conditional** | Appwrite has an OAuth2/OIDC provider adapter (including Keycloak), but Appwrite still creates its own session. Use only when Appwrite is the app backend and Keycloak is the enterprise IdP. |
| NestJS + Keycloak | **Recommended** | Clear split: Keycloak authenticates, NestJS authorizes and owns domain data. The reference service proves the integration. |
| NestJS + Supabase | **Conditional** | Good when Supabase is only Postgres/RLS or storage and NestJS owns identity and domain. Bad if both issue tokens or both own the same tables. |
| NestJS + Appwrite | **Conditional** | Use Appwrite for storage/functions only; do not duplicate auth or the primary database. |
| Appwrite + Supabase | **Avoid** | Two BaaS systems with overlapping auth, database, storage and realtime. Pick one system of record. |
| Keycloak + Supabase Auth + NestJS | **Avoid** | Three token issuers and three role models. Choose one identity authority. |

### The one-owner rule

Write down the owner for each row before choosing a platform:

| Decision | Must have exactly one owner |
|---|---|
| User credentials, MFA, federation | Keycloak, Supabase Auth or Appwrite Auth |
| Access-token issuer and signing keys | The chosen IdP |
| Authoritative tenant membership | The application database (or the IdP only if it is the system of record for membership) |
| Domain data | One database/BaaS |
| File bytes | One storage service |
| Event bus | One broker/outbox pipeline |

If two systems claim the same row, you have a consistency project, not an architecture.

## Migration and lock-in

- **Supabase → plain Postgres/NestJS** is the easiest exit: the data is already Postgres. Replace
  PostgREST/GoTrue calls with your API and keep RLS as defence in depth. Budget for auth migration
  (password hashes may not be exportable; plan a reset or a dual-run).
- **Appwrite → custom backend** is harder: export collections/documents, re-model relations, replace
  the permission model, and migrate file URLs. Keep an adapter layer around SDK calls from day one.
- **Keycloak → another OIDC provider** is mostly standards-based; export users (without passwords),
  recreate clients/mappers, and run a dual-login window. Test token claims, not just login.
- **NestJS → anything** is code, not data; the expensive part is the domain logic, which is portable
  if it is not coupled to framework decorators in the core.

## Selection checklist

Answer these before writing code:

1. Is the primary data relational? If yes, Supabase or NestJS+Postgres; if no, Appwrite is viable.
2. Who owns identity? If enterprise SSO/MFA is required, Keycloak. If consumer-only and speed matters,
   the BaaS auth may be enough.
3. Is per-tenant physical isolation required? If yes, design schema/database-per-tenant; do not assume
   row filters are enough.
4. What is the busiest query and its index? If you cannot answer, you are not ready for a BaaS schema.
5. What happens when the BaaS is down? Define the degraded mode and the status page contract.
6. What is the exit plan and the data export format? Write it before launch, not after an incident.

Repository evidence and licenses: [repositories/appwrite](repositories/appwrite.md),
[repositories/supabase](repositories/supabase.md), [repositories/nestjs](repositories/nestjs.md),
[repositories/keycloak](repositories/keycloak.md). Blueprints:
[blueprints/baas-first](blueprints/baas-first.md), [blueprints/modular-monolith](blueprints/modular-monolith.md),
[blueprints/identity-federation](blueprints/identity-federation.md).
