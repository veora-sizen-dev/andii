# Composition matrix — what may be combined, and why

## The rule

Each capability has exactly one owner. A combination is allowed only when the owners are different
capabilities and the integration contract is explicit. "Two is safer" is false for systems of record
and identity providers; it creates two truths to reconcile.

| Capability | Allowed owners | Must not have two owners |
|---|---|---|
| Identity/credentials | Keycloak, Supabase Auth, Appwrite Auth | Yes |
| Access-token issuer | The chosen IdP | Yes |
| Domain data/system of record | Supabase Postgres, Appwrite Databases, your PostgreSQL | Yes |
| Tenant membership | Your app DB (or IdP if it is the membership system of record) | Yes |
| Files | Supabase Storage, Appwrite Storage, S3 | Yes |
| Events | Outbox + one broker/queue | Yes |
| API gateway/rate limit | Envoy/Kong/Nginx/API gateway | Not an IdP |

## Pairwise matrix

| A + B | Verdict | Allowed pattern | Forbidden pattern |
|---|---|---|---|
| Supabase + Keycloak | Conditional | Supabase Auth uses Keycloak as external OIDC provider; Supabase still issues JWTs; map claims and test PostgREST/RLS | Sending Keycloak tokens to PostgREST without configuring JWT verification/claims |
| Appwrite + Keycloak | Conditional | Appwrite uses Keycloak as an OIDC/OAuth2 provider; Appwrite session remains | Treating Keycloak roles as Appwrite permissions without mapping |
| NestJS + Keycloak | Recommended | Keycloak authenticates; NestJS validates JWTs, owns authz/domain/data | NestJS re-implementing login/password storage |
| NestJS + Supabase | Conditional | Supabase as Postgres/RLS or storage; NestJS owns identity/domain/API | Both issue tokens; both own the same tables |
| NestJS + Appwrite | Conditional | Appwrite for storage/functions; NestJS owns API/authz/data | Two auth systems/two primary databases |
| Appwrite + Supabase | Avoid | — | Two BaaS platforms with overlapping auth/db/storage/realtime |
| Keycloak + Supabase Auth + NestJS | Avoid | — | Three token issuers/role models |
| Keycloak + Appwrite Auth + NestJS | Avoid | — | Two identity systems plus app authz |

## Decision table

| Requirement | Choose | Add | Do not add |
|---|---|---|---|
| Fast MVP, relational data | Supabase | Edge Functions for glue | Keycloak unless SSO required |
| Fast MVP, document data | Appwrite | Functions for glue | Supabase |
| Enterprise SSO + custom domain | NestJS + Keycloak | PostgreSQL + RLS | Supabase Auth/Appwrite Auth |
| Complex authz, no SSO | NestJS + managed IdP | Policy engine | Keycloak if ops capacity is low |
| B2B organizations + SSO | Keycloak (organizations) + NestJS | Tenant membership table | Realm-per-tenant for every signup |
| Event-heavy integrations | NestJS + PostgreSQL outbox | Queue/broker | Direct dual writes |
| Mobile-only CRUD + files | Supabase or Appwrite | Storage/realtime | Custom NestJS for everything |

## Hybrid integration contracts

### NestJS + Supabase (Postgres/RLS only)

- Supabase Auth disabled or unused; NestJS validates Keycloak/other IdP tokens.
- NestJS connects with a dedicated DB role; RLS session variables set per transaction.
- Supabase Studio can be used for operations, but schema changes go through migrations.
- Do not expose PostgREST to the Android app if NestJS is the API; two API surfaces confuse authz.
- Service-role key stays server-side; never in Android.

### NestJS + Appwrite (storage/functions only)

- Appwrite Auth/Databases unused; NestJS owns identity/data.
- NestJS issues short-lived upload URLs or proxies Appwrite storage calls; file metadata in Postgres.
- Appwrite Functions can handle image processing, but must verify a NestJS-signed job token/HMAC.
- Avoid duplicating tenant/permission models; Appwrite bucket permissions are infrastructure-level.

### Keycloak + Supabase (SSO requirement)

- Configure Keycloak as an external OIDC provider in Supabase Auth; Supabase issues its own JWTs.
- Map Keycloak roles/tenant claims into Supabase JWT claims; test RLS/PostgREST.
- Accept that there are two identity layers; document which one owns MFA/federation and which owns
  app sessions.
- Do not send Keycloak tokens directly to Supabase services unless you configure Supabase to verify
  them (JWT secret/JWKS) and the claims match.

## Anti-patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| Two BaaS platforms | Duplicate auth/db/storage/realtime; sync jobs; double cost | Pick one system of record |
| Two IdPs | Two token formats/role models; inconsistent logout/MFA | One IdP; federate if needed |
| BaaS + custom auth "for control" | Users duplicated; password resets split | Use BaaS auth or replace it, not both |
| NestJS wrapper over every BaaS endpoint | Distributed monolith with extra latency | Use the BaaS SDK directly or own the API |
| Microservices per CRUD table | Network/ops explosion | Modular monolith until a driver |
| Shared database across services | Hidden coupling/schema conflicts | Per-service schema/contract |
| Keycloak as API gateway/rate limiter | Not designed for it; no API limits | Gateway + app limits |

## Review questions

1. Which system is the source of truth for each row?
2. Which system issues the token the API trusts?
3. If both systems store users, how are they linked and which one wins on conflict?
4. What happens when the secondary system is down? Is the primary still usable?
5. How do you export/migrate off each component?
6. Who owns upgrades, backups and incidents for each component?
7. Is the integration contract versioned/tested, or just "it works in staging"?

If you cannot answer 1–3 in one sentence each, the composition is not ready.
