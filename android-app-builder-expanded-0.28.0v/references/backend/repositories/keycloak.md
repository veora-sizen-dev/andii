# Repository evidence — Keycloak

## Snapshot

| Field | Value |
|---|---|
| Repository | `https://github.com/keycloak/keycloak.git` |
| Pinned commit | `8e7f0ca5fe7ff65e724d0ac5ce2cd1a0d2ecefdc` |
| Latest release at audit | `26.8.2` (2026-11-05); repo HEAD is `999.0.0-SNAPSHOT` |
| License | Apache-2.0 (`LICENSE.txt`, file headers) |
| Runtime | Java 21, Quarkus, PostgreSQL/H2, Infinispan cache, admin REST/console |
| Clone used | `/home/ubuntu/work/repos/keycloak` (shallow) |
| Runtime test | **Keycloak 26.8.2 distribution run** in dev mode; realm provisioned; 12/12 runtime checks pass |

## Inspected components

| Component | Path | What it showed |
|---|---|---|
| Features | `README.md` | User federation, strong auth, user management, fine-grained authorization |
| OIDC authorization | `services/src/main/java/org/keycloak/protocol/oidc/endpoints/AuthorizationEndpoint.java` | GET/POST, PKCE, request object, organizations |
| Token endpoint | `.../TokenEndpoint.java` | Grants, DPoP, client policies |
| Other endpoints | `TokenIntrospectionEndpoint.java`, `TokenRevocationEndpoint.java`, `UserInfoEndpoint.java`, `LogoutEndpoint.java` | Introspection, revocation, userinfo, RP-initiated logout |
| Authenticators | `services/src/main/java/org/keycloak/authentication/authenticators/*` | Browser, direct grant, client auth, OTP, WebAuthn/passkeys, recovery codes |
| Identity brokering | `services/src/main/java/org/keycloak/broker/*` | OIDC, SAML, OAuth, Kubernetes, SPIFFE, OID4VP |
| Authorization services | `authz/policy/common/src/main/java/org/keycloak/authorization/policy/provider/*` | 13 policy providers: aggregate, client, client-scope, group, JS, regex, resource, role, scope, time, UMA, user |
| Realm model | `server-spi/src/main/java/org/keycloak/models/RealmModel.java` | Realm as config boundary; `isOrganizationsEnabled` |
| Organizations | `OrganizationModel.java`, `OrganizationProvider.java`, JPA entities | B2B tenants inside a realm |
| Admin REST | `services/src/main/java/org/keycloak/services/resources/admin/*` | Users, clients, roles, realms, sessions, events |
| Storage | `model/jpa`, `model/infinispan`, `model/storage` | JPA entities/Liquibase, cache, user storage SPI |
| Tests | `tests/`, `testsuite/`, `integration/` | Base, clustering, conformance, custom providers, migration |

## Extracted patterns and actual use

| Pattern | Used in | How |
|---|---|---|
| Authorization code + PKCE | `04-identity-oauth-oidc.md`; `assets/backend/keycloak/setup_realm.py` | Public Android client, S256 required, exact redirects |
| Realm/client/role model | `04-identity-oauth-oidc.md`, `05-authorization-rbac-abac.md` | Realm roles, confidential API client, service account |
| Audience + tenant mappers | `04-identity-oauth-oidc.md`; `setup_realm.py` | `aud=saas-api`, `tenant_id` from managed user attribute |
| Brute-force protection | `04-identity-oauth-oidc.md`; `runtime_checks.py` | Realm hardening check |
| Authorization services | `05-authorization-rbac-abac.md` | When to use 13 policy providers vs code-level policy |
| Realm/Organizations tenancy | `06-multi-tenancy.md` | Realm vs organization boundary; realm-per-tenant cost |
| Admin REST | `setup_realm.py`, `export_realm.py` | Idempotent provisioning and sanitized export |
| Token introspection | `runtime_checks.py` | Active token, tenant claim, audience |

## Runtime evidence

Environment: Keycloak 26.8.2 distribution, dev mode, port 8081, H2 file database, JDK 21, disposable
realm `saas-reference` (and a second reproducible realm `saas-reference-repro`).

| Check | Result |
|---|---|
| Discovery issuer/PKCE/endpoints | pass |
| Client-credentials token signature + claims | pass (`aud` includes `saas-api`, `tenant_id=tenant-a`, `tenant-admin`) |
| User token claims | pass (`user-1`, tenant-a, member) |
| Token introspection | pass (active, tenant, audience) |
| PKCE S256 accepted | pass (`login_required` at prompt=none, not `invalid_request`) |
| PKCE `plain` rejected | pass (`invalid_request`) |
| Android public client config | pass (public, S256, no direct grants) |
| Realm isolation (issuer mismatch) | pass (Nest API returns 401 for a token from another realm) |
| Nest accepts trusted realm | pass (200, rate-limit headers, tenant-scoped list) |
| Nest tenant mismatch | pass (403 `tenant_mismatch`) |
| Admin API requires auth | pass (401) |
| Realm hardening | pass (brute-force on, 300 s access token) |

Evidence: `assets/backend/keycloak/runtime-evidence.json`; setup/export/check scripts in the same
directory.

## Compatibility notes

- **Version:** 26.8.2 is the tested distribution; repo HEAD is a snapshot and may differ. Pin the
  distribution and read release notes before upgrading. Realm export formats and admin APIs can change.
- **User profile:** Keycloak 26 hides unmanaged attributes by default. The setup script sets
  `unmanagedAttributePolicy=ENABLED` for the disposable realm; production should define `tenant_id`
  as a managed attribute with validation/permissions.
- **Direct grants:** enabled on `saas-api` only for test convenience. Disable in production; use
  authorization code + PKCE for users and client credentials only for machine clients.
- **Full scope:** the API client uses `fullScopeAllowed=true` so realm roles appear in the token. A
  stricter setup can use explicit role scope mappings; test the resulting claims.
- **No built-in rate limiting/API gateway:** Keycloak is an IdP, not an edge. Put rate limits/WAF at
  the gateway and in the API. Brute-force protection is not a substitute for API rate limits.
- **Operational weight:** JVM + database + cache; HA needs a shared DB, clustered cache, TLS/proxy
  configuration and capacity testing. `start-dev` is not production.
- **Realm-per-tenant:** simple isolation but heavy at thousands of tenants; consider organizations or
  a shared realm with tenant claims, and load-test the admin plane.
- **License:** Apache-2.0; retain notices. Themes/extensions are separate works; check their licenses.

## What was not verified

No HA/cluster, no external PostgreSQL (runtime used H2), no SMTP/email verification, no MFA/passkey
enrollment, no SAML brokering, no load test, no production TLS/proxy. The authorization-services
policies were read, not executed. A future cycle should run Keycloak against PostgreSQL in a cluster,
configure MFA/passkeys and an external OIDC/SAML broker, and test token revocation/introspection at
scale.

## Receiving skill modules

`02-baas-selection.md`, `04-identity-oauth-oidc.md`, `05-authorization-rbac-abac.md`,
`06-multi-tenancy.md`, `12-scalability-deployment.md`, `13-security-testing.md`,
`blueprints/identity-federation.md`.
