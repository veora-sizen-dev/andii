# Backend repository research notes (cycle 003)

Recorded 2026-12-12 from shallow clones in /home/ubuntu/work/repos. All paths below are relative to each clone root unless stated. Latest releases checked via GitHub API on 2026-12-12.

## Appwrite/appwrite

- Commit: c41036ec720ab13af26e03f25c2d765b0db3e008
- Latest release: 2.8.0 (2026-12-08); older 2.7.5, 1.9.11 (2026-12-02).
- License: BSD-3-Clause (`composer.json` license, `LICENSE`).
- Runtime stack: PHP (Utopia framework), hybrid monolith-microservice, workers, Swoole realtime, MariaDB/Postgres/MySQL options, Redis, S3-compatible storage.
- README architecture section lines 262-291: REST/Realtime/GraphQL/S3 -> security layer -> Auth/Databases/Functions/Sites/Messaging/Storage/Avatars/Locale -> Executor/Queue/Cache/Browser/SMTP/Embeddings -> DB/Workers/Open Runtimes.
- Products in README: Auth, Databases (managed PostgreSQL/MySQL option), Storage, Functions, Sites, Messaging, Firewall, Realtime, MCP.
- Rate limit: `app/controllers/shared/api.php` lines 630-694. Per-route `abuse` labels; `Limit` objects carry key parts, max, window, failures-only vs attempts, everyone vs trusted; fail-open on limiter outage (line 669-673); headers X-RateLimit-Limit/Remaining/Reset (662-664); reserved failure hits released when another limit refuses (676-688); trusted keys/privileged console callers not counted for throughput-only limits (638-641); per-project multiplier (643-644).
- Abuse key parts: `src/Appwrite/Abuse/Limit.php` lines 22-80. PARTS = projectId,userId,userAgent,ip,url,method,chunkId; per-caller key must include projectId or ip (lines 50-57); `attempts` vs `failures` semantics (65-80).
- OIDC provider: `src/Appwrite/Auth/OAuth2/Oidc.php` lines 10-120. Authorization code flow, scopes openid/profile/email, state JSON, prompt/max_age, token exchange with client_secret, refresh token. 70+ OAuth2 adapters incl. Keycloak, Auth0, Okta, Entra/Microsoft, Google.
- PKCE: `src/Appwrite/Auth/OAuth2/PKCE.php` lines 8-140. RFC 7636, S256 only, verifier 64 random bytes -> 86 chars, encrypted into state with AES-128-GCM because state is visible in redirect/history/referrer (lines 8-23, 95-111).
- Permission model: `src/Appwrite/Platform/Permission.php` lines 18-36. Team-wide and project-wide roles: owner/developer; role strings `team:<teamId>/owner`, `team:<teamId>/project-<projectId>-owner`.
- Resource permissions: e.g. `src/Appwrite/Utopia/Messaging/Adapter/Console.php` lines 171-182 (Permission::read(Role::user(...)), team roles).
- API versioning: `/v1` URI prefix (`app/controllers/general.php:1597`, `/v1/ping` at 1750); OpenAPI 3.0.0 spec generation in `src/Appwrite/SDK/Specification/Format/OpenAPI3.php:228`, release files `open-api3-<version>-<family>.json` in `src/Appwrite/SDK/Specification/Release.php:18`.
- GraphQL: `src/Appwrite/Platform/Modules/GraphQL/Http/GraphQL/Create.php` and `Get.php`; REST/Realtime/GraphQL all supported.
- Realtime: `app/realtime.php` lines 1-80 (Swoole, PubSub pool, message handlers Authentication/Ping/Presence/Subscribe/Unsubscribe); `src/Appwrite/Realtime/Message/Handlers/Authentication.php` lines 27-90 (session token decode, project-scoped connection, cache purge).
- Functions: `src/Appwrite/Platform/Modules/Functions/Workers/Jobs.php` lines 47-70 and 250-298. open-runtimes jobs-service callbacks; at-least-once events deduped under per-deployment lock; log streaming; outcome/runtime arrival; webhooks + event-triggered functions; build artifacts.
- Storage: `src/Appwrite/Storage/Encryption.php` lines 14-90. Segmented encryption; per-file random key wrapped by `_APP_OPENSSL_KEY_V*`; key version stored in file metadata; range reads for segmented uncompressed files; AES-128-GCM.
- Tenancy: project is the primary boundary; projectId in permissions and abuse keys; new Organization module `src/Appwrite/Platform/Modules/Organization/Http/Projects/*` (2.x) for org/project transfers.
- Tests: PHPUnit config `phpunit.xml`; E2E tests in `tests/` (not run here; Docker unavailable).
- When to use: fast BaaS for mobile apps, unified auth/db/storage/functions/realtime, self-host or cloud, MCP/agent integration. Avoid: complex relational queries/joins, SQL-first workflows, advanced policy engines, when vendor lock-in or PHP ops is a concern, or when you need per-tenant database isolation at scale.

## Supabase/supabase

- Commit: 6cf74b7e208c3682e80d6fc0046357675a48177d
- Latest release: v1.26.08 (2026-08-07); tags v1.26.07, v1.26.05, etc.
- License: Apache-2.0 repository (`LICENSE`, `package.json`); many workspace packages MIT (packages/*/package.json).
- README: "Postgres development platform"; hosted Postgres, Auth/Authz, auto APIs REST/GraphQL/Realtime, DB functions + Edge Functions, Storage, AI/vector, dashboard.
- Architecture (README): Postgres; Realtime Elixir server reads WAL, broadcasts JSON over WebSockets; PostgREST turns Postgres into REST; GoTrue JWT auth API; Storage REST API on S3 with Postgres permissions; pg_graphql; postgres-meta; Envoy.
- Important: main repo is a platform monorepo (Studio, docs, CLI config, docker). Core services are separate repos/images: supabase/realtime, supabase/auth (GoTrue), supabase/storage, supabase/postgres, supabase/edge-runtime. Evidence: README links + `docker/docker-compose.yml` images.
- Docker compose services/lines: studio 15 (image 17), api-gw 73 (envoy 75), auth 116 (gotrue v2.199.0 line 118), rest 265 (postgrest v14.18 267), realtime 299 (v2.177.1 302), storage 361 (storage-api v1.98.7 363), imgproxy 421, meta 449, functions 479 (edge-runtime v1.79.2 481), db 522 (postgres 17.6.1.136 525), supavisor 577.
- Auth env: `GOTRUE_JWT_ADMIN_ROLES: service_role`, `GOTRUE_JWT_AUD: authenticated`, `GOTRUE_JWT_DEFAULT_GROUP_NAME: authenticated`, `GOTRUE_JWT_EXP`, legacy HS256 `GOTRUE_JWT_SECRET`, asymmetric `GOTRUE_JWT_KEYS` JWKS, issuer `API_EXTERNAL_URL` (docker-compose lines 152-164). Redirect allow-list `GOTRUE_URI_ALLOW_LIST` (149). DB pool sizes 10 (144-146).
- Auth rate limits docs: `apps/docs/content/guides/auth/rate-limits.mdx` lines 19-29: per-endpoint limits, token bucket for IP-based limits, 429 over_request_rate_limit/over_email_send_rate_limit/over_sms_send_rate_limit, `Sb-Forwarded-For` handling.
- RLS docs: `apps/docs/content/guides/database/postgres/row-level-security.mdx`. Key lines: enable RLS + grants (120), policies per operation (246), `auth.uid()` (265), SELECT `using ((select auth.uid()) = user_id)` (275), INSERT `with check` (286), UPDATE using + with check (297-298), DELETE using (317), roles `to authenticated` (510-527), indexes (537-544), wrap functions in `select` for initPlan caching (589-607), views (617), helper functions (633).
- RLS performance: `.../row-level-security-performance.mdx` lines 13-155: index filter columns, `Rows Removed by Filter`, avoid joins in policies, security definer function for join table.
- RLS testing: `.../testing-row-level-security.mdx` lines 16-292: pgTAP tests in one transaction; `set local role`; `set local request.jwt.claim.sub`; test through anon/authenticated roles; Vitest client tests; "test through roles" (285).
- Realtime auth: `apps/docs/content/guides/realtime/authorization.mdx` lines 8-138: RLS policies on `realtime.messages`; private channels; broadcast/presence; realtime schema locked; RLS already enabled; policy query rolled back; `extension` field.
- Realtime architecture: `.../realtime/architecture.mdx` lines 65-89: publication on `realtime.messages`, WAL, JSON over WebSockets, partitioned by day, authorization.
- Edge Functions auth: `apps/docs/content/guides/functions/auth-headers.mdx` lines 8-50: platform `verify_jwt` default; 401 before code; `apikey` vs Authorization; disable for webhooks/service calls.
- Kotlin Android example: `examples/product-sample-supabase-kt/`. `di/SupabaseModule.kt` lines 28-40: createSupabaseClient with URL + publishable key; install Postgrest, GoTrue with `FlowType.PKCE`, scheme "app", host "supabase.com", Storage. `DeepLinkHandlerActivity.kt` lines 34-40: `handleDeeplinks(intent)`. `AuthenticationRepositoryImpl.kt` lines 12-43: email/password and Google sign-in. Hilt DI.
- Config: `supabase/config.toml` project_id, API schemas, max_rows 1000, db major_version 15, storage 50MiB, auth site_url/redirect URLs/JWT expiry.
- When to use: SQL-first SaaS, relational data, RLS, Postgres extensions, realtime, storage, edge functions; strong fit for Android via supabase-kt. Avoid: complex domain workflows that need a custom backend, teams unwilling to own Postgres/RLS performance, strict per-tenant physical isolation without schema/db-per-tenant design, or when BaaS lock-in is unacceptable.

## NestJS/nest

- Commit: bfebc75880b4b90f7e869a3bf3e691a6a1986783
- Latest release: v12.6.3 (2026-11-26); repo package.json version 12.0.0 (monorepo source baseline). npm @nestjs/core latest 12.6.3.
- License: MIT (`LICENSE`, package.json).
- ESM: @nestjs/core@12.6.3 `"type": "module"`, exports `./index.js`; TypeScript NodeNext + `.js` relative imports required.
- README: modules, DI, one place each for validation/auth/error handling; Express/Fastify/node:http; NodeAdapter ~3% fewer req/s than Fastify, ~50% more than Express; first-party package table includes @nestjs/authentication, @nestjs/authorization, @nestjs/resilience, @nestjs/idempotency, @nestjs/outbox, @nestjs/webhooks, @nestjs/locks, @nestjs/storage, @nestjs/drizzle, @nestjs/typeorm.
- Core: `packages/core` modules/DI/router/guards/interceptors/pipes; `packages/core/injector/module.ts` lines 44-80 Module class (imports/providers/controllers/exports).
- Versioning: `packages/common/enums/version-type.enum.ts` URI/HEADER/MEDIA_TYPE/CUSTOM; `packages/core/nest-application.ts` lines 442-447 `enableVersioning`; `VERSION_NEUTRAL` support in router.
- Guards: sample `sample/19-auth-jwt/src/auth/auth.guard.ts` lines 13-51 (CanActivate, Reflector public metadata, Bearer extraction, JwtService.verifyAsync, request.user). `auth.module.ts` lines 10-28 registers `APP_GUARD` globally and JwtModule.
- Microservices: `packages/microservices/enums/transport.enum.ts` TCP/REDIS/NATS/MQTT/GRPC/RMQ/KAFKA; clients/servers/serializers/deserializers; 365 spec files under packages.
- WebSockets: `packages/websockets` gateways/adapters; `sample/02-gateways/src/events/events.gateway.ts` lines 12-29 (`@WebSocketGateway`, `@SubscribeMessage`, `@MessageBody`, `@WebSocketServer`); Redis adapter sample `sample/02-gateways/src/adapters/redis-io.adapter.ts`.
- GraphQL: not in monorepo; separate `@nestjs/graphql` package/repo (README first-party table does not list it; `packages` has no graphql). Note as external first-party package.
- Outbox: `sample/37-outbox/README.md` (transactional outbox with @nestjs/outbox, Postgres/Drizzle, relay, dead letters, TCP analytics consumer, PGlite e2e); `src/orders/orders.service.ts` lines 26-59 writes order + outbox messages in one transaction, `outbox.notify()` after commit.
- Testing: Vitest configs; 365 `*.spec.ts` files under packages; samples have e2e.
- When to use: custom domain logic, complex authz/multi-tenancy, long-lived SaaS backend, REST/GraphQL/microservices/WebSocket in one framework, TypeScript team. Avoid: simple CRUD prototypes where BaaS is enough, teams without Node/TS ops, or when you need a batteries-included admin UI/auth server (pair with Keycloak).

## Keycloak/keycloak

- Commit: 8e7f0ca5fe7ff65e724d0ac5ce2cd1a0d2ecefdc
- Latest release: 26.8.2 (2026-11-05). Repo HEAD is 999.0.0-SNAPSHOT (dev); runtime test used 26.8.2 distribution.
- License: Apache-2.0 (`LICENSE.txt`, headers).
- README: open source identity and access management; user federation, strong authentication, user management, fine-grained authorization.
- OIDC endpoints: `services/src/main/java/org/keycloak/protocol/oidc/endpoints/AuthorizationEndpoint.java` (GET/POST, PKCE/request object/organizations), `TokenEndpoint.java` (POST, grants, DPoP, client policies), `TokenIntrospectionEndpoint.java`, `TokenRevocationEndpoint.java`, `UserInfoEndpoint.java`, `LogoutEndpoint.java`.
- Auth flows: `services/src/main/java/org/keycloak/authentication/authenticators/*` (browser, direct grant, client auth, OTP, WebAuthn, passkeys, recovery codes); required actions; action tokens.
- Identity brokering: `services/src/main/java/org/keycloak/broker/*` (OIDC, SAML, OAuth, Kubernetes, SPIFFE, OID4VP).
- Authorization services: `authz/policy/common/src/main/java/org/keycloak/authorization/policy/provider/*`: Aggregate, Client, ClientScope, Group, JS, Regex, Resource, Role, Scope, Time, UMA, User (13 policy providers). Docs `docs/guides/authorization-services/{overview,policies,permissions,resources,policy-enforcers,policy-evaluation-tool}.adoc`.
- Tenancy: realm is the tenant/config boundary (`server-spi/src/main/java/org/keycloak/models/RealmModel.java` line 35 interface, 74 getId, 116 isOrganizationsEnabled); Organizations feature for B2B within a realm (`server-spi/src/main/java/org/keycloak/models/OrganizationModel.java`, `OrganizationProvider.java`, JPA entities, `AuthorizationEndpoint.java` imports OrganizationModel/Organizations).
- Admin REST: `services/src/main/java/org/keycloak/services/resources/admin/*`; admin UI `js/apps/admin-ui`.
- Model/storage: `model/jpa` (JPA entities, Liquibase migrations), `model/infinispan` (cache), `model/storage` (user storage SPI), `server-spi`/`server-spi-private` provider interfaces.
- Tests: `tests/` (base, clustering, conformance, custom-providers, migration-util), `testsuite/`, `integration/`.
- No built-in API rate limiter/API gateway; pair with Envoy/Kong/Nginx or app-level limits. No serverless functions. Heavy JVM/DB footprint; tuning/HA docs in `docs/guides/high-availability`, `docs/guides/observability`.
- Runtime test (this cycle): Keycloak 26.8.2 dev mode on 8081, realm `saas-reference`, client `saas-api` (confidential, service account, direct grants for tests), public `android-app` (PKCE S256, redirect app://callback), roles tenant-admin/member/auditor, users user-1 (tenant-a/member), user-3 (tenant-b/member), admin-1 (tenant-a/tenant-admin), service account tenant-a/tenant-admin. Protocol mappers: audience `saas-api`, user attribute `tenant_id`. Token verified: iss, aud [saas-api, account], tenant_id tenant-a, realm_access.roles includes tenant-admin; discovery code_challenge_methods_supported [plain,S256].
- When to use: enterprise SSO (OIDC/SAML), federation, MFA/passkeys, fine-grained authorization, B2B organizations, multi-tenant identity. Avoid: small consumer apps with simple auth (operational overhead), ultra-low-latency edge token issuance without tuning, or as a general API gateway/rate limiter; realm-per-tenant can become heavy at scale.

## Cross-repo composition rules (draft)

- Supabase Auth + Keycloak = duplicate IdPs; choose one. Keycloak can federate to Supabase Auth only if Supabase is an OIDC provider, which it is not by default (it is an auth server with its own tokens); avoid.
- Appwrite + Supabase = duplicate BaaS (auth/db/storage/realtime); pick one unless one is explicitly a subsystem (e.g., Supabase Postgres as Appwrite's managed DB is not a standard composition).
- NestJS + BaaS: valid only when NestJS owns domain/workflow/authz and BaaS provides one capability (e.g., Supabase Postgres/RLS or Appwrite storage), with a clear system of record and no duplicate identity.
- Keycloak + NestJS: strong fit; Nest validates JWTs via JWKS, maps realm/client roles, tenant claim; Keycloak handles login/MFA/federation.
- Keycloak + Supabase: possible only if Supabase uses Keycloak as external OIDC provider (Supabase Auth supports external providers) but then Supabase Auth still issues its own JWTs; complex, only for specific migration/SSO needs.
- Appwrite + Keycloak: Appwrite can use Keycloak as an OAuth2/OIDC provider (`src/Appwrite/Auth/OAuth2/Keycloak.php`), but Appwrite still issues its own session; use only when Appwrite is the app backend and Keycloak is the enterprise IdP.

## Environment facts

- No Docker; Appwrite/Supabase full stacks not run. Postgres 16.16 installed and used for RLS tests. Keycloak 26.8.2 distribution run on JVM 21. NestJS 12.6.3 reference service built/tested with Vitest + SWC.
