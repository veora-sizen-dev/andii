# Repository evidence — Supabase

## Snapshot

| Field | Value |
|---|---|
| Repository | `https://github.com/supabase/supabase.git` |
| Pinned commit | `6cf74b7e208c3682e80d6fc0046357675a48177d` |
| Latest release at audit | `v1.26.08` (2026-08-07); tags `v1.26.07`, `v1.26.05` |
| License | Apache-2.0 repository (`LICENSE`, `package.json`); many workspace packages MIT (check each `packages/*/package.json`) |
| Runtime | Postgres + GoTrue + PostgREST + Realtime (Elixir) + Storage + Edge Runtime (Deno) + Envoy + Studio |
| Clone used | `/home/ubuntu/work/repos/supabase` (shallow) |
| Runtime test | **Not run** — no Docker daemon; repository/docs/Kotlin example inspection only |

## Repository shape

The main repository is a **platform monorepo** (Studio, CLI/config, docs, Docker Compose, examples),
not the implementation of every service. Core services live in separate repositories/images:
`supabase/realtime`, `supabase/auth` (GoTrue), `supabase/storage`, `supabase/postgres`,
`supabase/edge-runtime`. The Docker Compose file pins the versions the project tests together.

| Service | Image/version in `docker/docker-compose.yml` |
|---|---|
| Studio | `supabase/studio:2026.11.30-shamu` |
| API gateway | `envoyproxy/envoy:v1.34.1` |
| Auth (GoTrue) | `supabase/gotrue:v2.199.0` |
| REST (PostgREST) | `postgrest/postgrest:v14.18` |
| Realtime | `supabase/realtime:v2.177.1` |
| Storage API | `supabase/storage-api:v1.98.7` |
| Edge Runtime | `supabase/edge-runtime:v1.79.2` |
| Postgres | `supabase/postgres:17.6.1.136` |
| Pooler (Supavisor) | `supabase/supavisor:2.7.4` |

## Inspected components

| Component | Path | What it showed |
|---|---|---|
| Architecture | `README.md` | Postgres, Realtime reads WAL, PostgREST, GoTrue, Storage, pg_graphql, postgres-meta, Envoy |
| Compose topology | `docker/docker-compose.yml` | Services, images, ports, env, health checks, volumes |
| Auth config | compose lines ~144–164 | JWT audience/expiry/admin roles, HS256 legacy secret, asymmetric `GOTRUE_JWT_KEYS`, issuer, redirect allow-list, pool sizes |
| Auth rate limits | `apps/docs/content/guides/auth/rate-limits.mdx` | Per-endpoint limits, token bucket for IP limits, 429 codes, `Sb-Forwarded-For` |
| RLS | `apps/docs/content/guides/database/postgres/row-level-security.mdx` | Enable RLS/grants, per-operation policies, `auth.uid()`, `USING`/`WITH CHECK`, roles, indexes, initPlan caching |
| RLS performance | `.../row-level-security-performance.mdx` | Index filter columns, `Rows Removed by Filter`, avoid joins, security-definer helper |
| RLS testing | `.../testing-row-level-security.mdx` | pgTAP, `set local role`, `request.jwt.claim.sub`, test through real roles |
| Realtime auth | `apps/docs/content/guides/realtime/authorization.mdx` | RLS on `realtime.messages`, private channels, broadcast/presence, policy query rollback |
| Realtime architecture | `.../realtime/architecture.mdx` | Publication on `realtime.messages`, WAL → JSON over WebSockets, partitions, authorization |
| Edge auth | `apps/docs/content/guides/functions/auth-headers.mdx` | `verify_jwt` default, 401 before code, `apikey` vs Authorization |
| Kotlin sample | `examples/product-sample-supabase-kt/` | `FlowType.PKCE`, scheme `app`, host `supabase.com`, Hilt, deep links, GoTrue/PostgREST/Storage |
| Config | `supabase/config.toml` | Project ID, API schemas, max rows 1000, DB major 15, storage 50 MiB, auth redirect URLs/JWT expiry |

## Extracted patterns and actual use

| Pattern | Used in | How |
|---|---|---|
| RLS + membership/ownership policies | `06-multi-tenancy.md`; `assets/backend/reference-sql/schema.sql` | Tenant + membership + owner checks; `FORCE RLS`; 11 tests |
| RLS performance discipline | `06-multi-tenancy.md` | Composite index, `select` wrapper, security-definer helper, no joins in hot policies |
| Realtime channel authorization | `07-realtime-events.md` | Private channels, RLS on `realtime.messages`, snapshot + cursor on reconnect |
| Edge `verify_jwt` | `08-serverless-functions.md` | JWT on by default; disable only with signature/replay protection |
| Auth JWT claims/lifetimes | `04-identity-oauth-oidc.md` | Audience/expiry/admin roles, asymmetric keys/JWKS, refresh rotation |
| Kotlin PKCE client | `04-identity-oauth-oidc.md` | `supabase-kt`, `FlowType.PKCE`, deep link handling |
| Postgres-first selection | `02-baas-selection.md` | When SQL/RLS beats a document BaaS; when it does not |

## Compatibility notes

- **License:** repository Apache-2.0; service/package licenses vary (many MIT). For redistribution,
  audit the specific package/image licenses and notices, not just the root `LICENSE`.
- **Versions:** Compose pins service versions; upgrading one service independently can break
  compatibility (GoTrue JWT settings, PostgREST schema cache, Realtime publication). Upgrade the stack
  as a tested set.
- **Auth:** Supabase Auth issues its own JWTs. If you also run Keycloak, you have two token issuers
  unless you use Supabase's external OIDC provider feature and accept Supabase-issued tokens. See the
  composition matrix; do not assume Keycloak tokens work with PostgREST without configuring the
  JWT secret/JWKS and claims.
- **RLS:** table owners bypass RLS unless `FORCE`; PostgREST uses roles (`anon`, `authenticated`,
  `service_role`). The `service_role` key bypasses RLS and must never reach Android.
- **Realtime:** RLS on `realtime.messages` is the authorization boundary; public channels are not
  tenant-isolated. Realtime is not a durable event log.
- **Postgres version:** Compose uses PostgreSQL 17.x; the reference SQL tests run on PostgreSQL 16.16.
  The RLS syntax used is compatible with both; test on your target major.
- **Android:** `supabase-kt` is a community SDK; pin versions, review its release notes and avoid
  shipping the service-role key. The sample is a product sample, not a security audit.

## What was not verified

The Supabase stack was not started; no GoTrue/PostgREST/Realtime/Storage/Edge runtime calls were
executed. RLS behavior was verified on a standalone PostgreSQL 16.16 with an equivalent schema, not
inside Supabase. A future cycle with Docker should run the compose stack, test RLS through
PostgREST/Realtime, exercise GoTrue PKCE and Edge `verify_jwt`, and record results.

## Receiving skill modules

`02-baas-selection.md`, `04-identity-oauth-oidc.md`, `05-authorization-rbac-abac.md`,
`06-multi-tenancy.md`, `07-realtime-events.md`, `08-serverless-functions.md`,
`09-storage.md`, `blueprints/baas-first.md`.
