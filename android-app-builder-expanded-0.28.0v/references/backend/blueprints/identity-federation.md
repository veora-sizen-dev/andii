# Blueprint — Keycloak identity federation + application backend

## When to use

- Enterprise SSO (OIDC/SAML), MFA/passkeys, LDAP/AD federation or B2B organizations are required.
- Multiple apps/services must share one identity and role model.
- You need central authorization administration (Keycloak authorization services) or UMA.
- You can operate Keycloak (JVM, DB, cache) or use a managed offering.

Avoid for a small consumer app with email/password only; the operational overhead is real.

## Topology

```text
Android (AppAuth/Custom Tabs, PKCE)
   │ 1. authorize + S256
   ▼
Keycloak realm ── federation ──▶ LDAP/AD/SAML/OIDC IdPs
   │ 2. code → tokens (access/refresh/ID)
   ▼
API (NestJS) ── JWKS/issuer/audience ──▶ policy + tenant guard ──▶ PostgreSQL
   │
   └─ service clients (client credentials) for machine jobs
```

## Realm/client design

| Object | Design |
|---|---|
| Realm | One per environment/product boundary; not per free tenant |
| Organizations | B2B tenants inside a realm (if the feature fits) |
| Roles | Realm roles for app-wide roles (`tenant-admin`, `member`, `auditor`); client roles for app-specific |
| Android client | Public, standard flow, PKCE S256 required, exact redirects, no direct grants |
| API client | Confidential, audience mapper for the API, service account only if needed |
| Mappers | `tenant_id` from managed attribute; realm roles; audience; avoid leaking extra claims |
| Users | Stable `sub`; email/username are attributes, not foreign keys |

## Token contract

- Access token 5–15 min; refresh rotation; ID token for client identity only.
- `aud` includes the API; `azp` is the client; `tenant_id` is a string; roles are explicit.
- The API validates signature/issuer/audience/expiry/alg via JWKS; never trusts `azp` for tenancy.
- Role changes take effect on the next token; sensitive actions re-check membership server-side.

## Federation

- OIDC/SAML: configure the broker, map claims/attributes, test account linking and duplicate emails.
- LDAP/AD: use user federation with a read-only bind account; map groups to roles; test sync/eviction.
- Social login: use identity brokering; do not create a second local password unless required.
- Account linking: require verified email and a deliberate link flow; prevent account takeover by
  email collision.

## Multi-tenancy

- Preferred: one realm + `tenant_id` claim + membership table in the app DB. Keycloak authenticates;
  the app owns tenant membership/authorization.
- Organizations: use when B2B tenant management (invitations, org roles, IdP per org) is a product
  feature; verify the version/feature flags and admin APIs.
- Realm-per-tenant: strong isolation but heavy at scale (realm count, admin plane, DB size, upgrades).
  Use only for a small number of enterprise tenants with a contractual need.

## Operations

- `start` (not `start-dev`), external PostgreSQL, Infinispan cache, TLS at a trusted proxy,
  `KC_HOSTNAME`/`KC_PROXY_HEADERS`, admin port restricted.
- Backups: DB + realm export; test restore and token issuance.
- Upgrades: read release notes, test in staging, back up, upgrade the distribution as a unit.
- Monitoring: login failures, token issuance latency, DB/cache health, admin actions, brute-force
  lockouts.
- Rate limits/WAF at the edge; Keycloak has no general API rate limiter.

## Security checklist

- [ ] PKCE S256 required; plain rejected; redirects exact.
- [ ] No direct grants in production; service accounts scoped/audienced.
- [ ] Brute-force protection, password policy, MFA/passkeys for admins.
- [ ] `tenant_id` is a managed attribute; unmanaged attributes disabled in production.
- [ ] Audience mapper per API; no token reuse across APIs.
- [ ] JWKS cache TTL + unknown-`kid` refresh; key rotation tested.
- [ ] Logout/revocation/refresh rotation implemented; stolen refresh token revokes family.
- [ ] Admin console not public; admin actions audited.
- [ ] Federation account-linking flow prevents email takeover.
