# Repository evidence — Appwrite

## Snapshot

| Field | Value |
|---|---|
| Repository | `https://github.com/appwrite/appwrite.git` |
| Pinned commit | `c41036ec720ab13af26e03f25c2d765b0db3e008` |
| Latest release at audit | `2.8.0` (2026-12-08); prior `2.7.5`, `1.9.11` |
| License | BSD-3-Clause (`LICENSE`, `composer.json`) |
| Runtime | PHP/Utopia, Swoole realtime, workers/queue, MariaDB/Postgres/MySQL, Redis, S3-compatible storage |
| Clone used | `/home/ubuntu/work/repos/appwrite` (shallow) |
| Runtime test | **Not run** — no Docker daemon in the audit environment; repository/source inspection only |

## Inspected components

| Component | Path | What it showed |
|---|---|---|
| Architecture | `README.md` lines 262–291 | Hybrid monolith/microservice: REST/Realtime/GraphQL/S3 → security → Auth/Databases/Functions/Sites/Messaging/Storage → executor/queue/cache/browser/SMTP/embeddings → DB/workers/Open Runtimes |
| Products | README feature list | Auth, Databases, Storage, Functions, Sites, Messaging, Firewall, Realtime, MCP |
| Abuse limits | `app/controllers/shared/api.php` lines 630–694 | Per-route limit specs; fail-open on limiter outage; `X-RateLimit-*`; reserved failure hits; trusted keys; per-project multiplier |
| Limit model | `src/Appwrite/Abuse/Limit.php` lines 22–80 | Key parts (project/user/IP/UA/URL/method/chunk); attempts vs failures; key must include project or IP |
| PKCE | `src/Appwrite/Auth/OAuth2/PKCE.php` lines 8–140 | S256 only; 64 random bytes → 86-char verifier; encrypted verifier inside state |
| OIDC | `src/Appwrite/Auth/OAuth2/Oidc.php` lines 10–120 | Authorization-code flow, scopes, state JSON, token exchange, refresh |
| Permissions | `src/Appwrite/Platform/Permission.php` lines 18–36 | Team/project roles, role string format |
| Storage encryption | `src/Appwrite/Storage/Encryption.php` lines 14–90 | Per-file key wrapped by versioned master key; segmented encryption; AES-128-GCM |
| Functions | `src/Appwrite/Platform/Modules/Functions/Workers/Jobs.php` lines 47–70, 250–298 | Open Runtimes jobs, at-least-once callbacks, per-deployment dedupe, log streaming |
| Realtime | `app/realtime.php`; `src/Appwrite/Realtime/Message/Handlers/Authentication.php` | Swoole/PubSub; auth/ping/presence/subscribe/unsubscribe; session decode and project binding |
| Versioning | `app/controllers/general.php` (`/v1`); `src/Appwrite/SDK/Specification/Format/OpenAPI3.php` | URI versioning; OpenAPI 3.0.0 generation |
| GraphQL | `src/Appwrite/Platform/Modules/GraphQL/Http/GraphQL/*` | REST/GraphQL/Realtime surfaces |
| Tests | `phpunit.xml`, `tests/` | PHPUnit/E2E suites; not executed here |

## Extracted patterns and actual use

| Pattern | Used in | How |
|---|---|---|
| Multi-dimensional abuse limits | `references/backend/10-rate-limits-resilience.md`; `reference-service/src/rate-limit/` | Per-IP + per-tenant/subject/route token buckets, headers, 429, retry hint |
| Fail-open limiter with logging | `10-rate-limits-resilience.md` | Documented as a deliberate availability choice; reference implementation uses fail-closed default |
| PKCE S256 + encrypted state | `04-identity-oauth-oidc.md` | Android PKCE rules, state/nonce, no verifier in logs |
| At-least-once function callbacks | `08-serverless-functions.md` | Idempotency key from event, dedupe, retry/dead-letter |
| Per-file envelope encryption | `09-storage.md` | Key versioning, segmented encryption, when to use application-level encryption |
| Project/team permission model | `05-authorization-rbac-abac.md`, `06-multi-tenancy.md` | Compared with RBAC/ABAC/RLS; limitations noted |
| URI versioning + generated OpenAPI | `11-api-versioning.md`, `03-api-design.md` | `/v1`, spec linting, contract tests |

## Compatibility notes

- **Language/runtime:** PHP/Swoole and its worker/queue topology are operationally different from a
  Node/Postgres stack. Adopting Appwrite means adopting its runtime and upgrade path, not just an SDK.
- **Data model:** document/collection-oriented. Complex joins, window functions and relational
  reporting are limited; use Supabase/NestJS+Postgres when SQL is central.
- **Permissions:** team/project roles are coarse. Fine-grained ABAC or per-resource policy
  administration needs application code/functions.
- **Versioning:** the `/v1` API and SDK versions move together; pin the server and SDK versions and
  read the upgrade notes. The audit used the repository HEAD, not a deployed instance.
- **License:** BSD-3-Clause is permissive; retain the copyright/notice. No copyleft obligation for
  proprietary SaaS use.

## What was not verified

The Appwrite server, console, database, storage and functions were not started. Claims about runtime
behavior are source-level, not execution evidence. The pack labels them accordingly. A future cycle
with Docker should run the official compose stack, exercise auth/PKCE, create a collection with
permissions, test rate limits and a function callback, and record results.

## Receiving skill modules

`02-baas-selection.md`, `04-identity-oauth-oidc.md`, `05-authorization-rbac-abac.md`,
`06-multi-tenancy.md`, `08-serverless-functions.md`, `09-storage.md`,
`10-rate-limits-resilience.md`, `11-api-versioning.md`, `blueprints/baas-first.md`.
