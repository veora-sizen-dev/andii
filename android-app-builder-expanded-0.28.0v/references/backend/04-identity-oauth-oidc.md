# 04 · Identity: OAuth 2.1, OIDC and Android PKCE

## The only flow a public Android client should use

Use **Authorization Code with PKCE** (S256). The app opens the system browser or Custom Tab, the user
authenticates at the IdP, the IdP redirects back to the app with a short-lived code, and the app
exchanges the code plus its private `code_verifier` for tokens. No client secret ships in the APK.
Implicit flow is obsolete. Resource Owner Password Credentials (direct grant) is for test harnesses
and legacy migrations, never for a production mobile app.

```text
Android app                         IdP                         API
    │ 1. authorize + code_challenge ─▶│                          │
    │◀─ 2. login + redirect code ─────│                          │
    │ 3. token + code_verifier ──────▶│                          │
    │◀─ 4. access/refresh/ID tokens ──│                          │
    │ 5. Bearer access token ───────────────────────────────────▶│
    │                                      6. verify JWKS/claims │
```

PKCE details that matter:

- `code_challenge = BASE64URL(SHA256(code_verifier))`, `code_challenge_method=S256`.
- `code_verifier` is 43–128 characters, high entropy, generated per authorization attempt, stored in
  memory or encrypted storage, and never logged.
- `state` is a separate random value, bound to the attempt, and validated on return. It prevents CSRF
  and authorization-code injection; PKCE does not replace it.
- `nonce` is required for OIDC ID tokens; validate it and the `iss`, `aud`, `azp`, `exp` and `iat`.
- Redirect URI must be exact-match registered. Prefer Android App Links (verified HTTPS host) over a
  custom scheme; if you use a custom scheme, assume another app can claim it and keep PKCE + state.
- Use `CustomTabsClient`/AppAuth or the provider SDK. Do not embed a WebView for login; it breaks
  cookie isolation, MFA and security policies.

Appwrite's PKCE implementation is a useful reference: S256 only, 64 random bytes → 86-character
verifier, and the verifier is encrypted into the `state` because state is visible in redirects,
history and referrers (`src/Appwrite/Auth/OAuth2/PKCE.php`). Supabase's Kotlin sample configures
GoTrue with `FlowType.PKCE`, scheme `app`, host `supabase.com`, and handles the deep link in a
dedicated activity (`examples/product-sample-supabase-kt`). Keycloak advertises
`code_challenge_methods_supported: ["plain","S256"]`; configure the client to require S256, not
merely support it.

## Token validation at the API

The API is a resource server. It does not redirect users and does not accept a session cookie from a
browser. It validates every access token:

1. **Signature** — fetch JWKS from the issuer's `jwks_uri`, select by `kid`, verify RS256/ES256 (or
   the algorithms you explicitly allow). Cache keys with a TTL and refresh on unknown `kid`.
2. **Issuer** — exact string match, including trailing slash rules and tenant realm path.
3. **Audience** — must contain this API's audience. Do not accept a token issued for another API
   just because it is signed by the same IdP.
4. **Time** — `exp` in the future, `nbf`/`iat` within a small clock tolerance (the reference uses 5
   seconds). Do not disable time checks to make tests pass.
5. **Algorithm** — allow-list only. Reject `none`, HS256 with a public JWKS, or algorithm confusion.
6. **Token type** — `typ`/`azp` sanity; reject ID tokens used as access tokens.
7. **Claims mapping** — subject, tenant, roles/scopes. Validate types and lengths; a `tenant_id`
   array or object is not a string.
8. **Revocation/introspection** — short-lived tokens are the primary control. For high-risk actions,
   introspect or check a revocation list; do not introspect every request at scale.

The reference verifier (`src/auth/jose-token.verifier.ts`) uses `jose`, a remote JWKS resolver with
cooldown, strict issuer/audience, an algorithm allow-list and explicit clock tolerance. Tests cover
wrong signature, wrong issuer, wrong audience, expired token, missing tenant and malformed claims.

### JWT claims: a practical minimum

```json
{
  "iss": "https://id.example.com/realms/saas",
  "sub": "c9487ad2-e17a-4093-aca8-abae287e0586",
  "aud": ["saas-api", "account"],
  "azp": "android-app",
  "exp": 1797039157,
  "iat": 1797038857,
  "jti": "onrtro:484e72cf-...",
  "tenant_id": "tenant-a",
  "realm_access": {"roles": ["member"]},
  "scope": "openid profile email"
}
```

- `sub` is the stable user identifier; never use email or username as the foreign key.
- `tenant_id` is a custom claim from a **managed** user attribute. Keycloak 26 hides unmanaged
  attributes by default; set `unmanagedAttributePolicy=ENABLED` or define the attribute in the user
  profile. The reference setup script does the former for a disposable realm.
- Roles in the token are a snapshot. If a role change must take effect immediately, check the
  database/authorization service for high-risk operations or use short token lifetimes.
- Do not put secrets, full permission lists or PII in the token. Tokens are bearer credentials and
  may be logged by proxies.

## Keycloak configuration that matches the reference

The setup script (`assets/backend/keycloak/setup_realm.py`) creates:

| Object | Configuration |
|---|---|
| Realm | `saas-reference`, brute-force protection on, access token 300 s, SSO idle 30 min |
| Roles | `tenant-admin`, `member`, `auditor` (realm roles) |
| Client `saas-api` | Confidential, service account, client secret, audience mapper `saas-api`, `tenant_id` attribute mapper, realm-roles mapper; direct grants **test only** |
| Client `android-app` | Public, standard flow, PKCE S256 required, redirects `app://callback` and `http://localhost:8080/callback`, no direct grants |
| Users | `user-1` (tenant-a/member), `user-3` (tenant-b/member), `admin-1` (tenant-a/tenant-admin) |
| Service account | `service-account-saas-api`, tenant-a, tenant-admin (for machine-to-machine tests) |

Runtime checks verify discovery, signature, issuer, audience, tenant claim, roles, introspection,
S256 acceptance, plain rejection, public-client configuration, realm isolation and API enforcement.
Results: `assets/backend/keycloak/runtime-evidence.json` (12/12 pass).

### Production changes from the reference realm

- Disable direct access grants on `saas-api`; use authorization code + PKCE for users and client
  credentials only for machine clients that truly need it.
- Give each API its own audience; do not reuse `account`.
- Rotate client secrets and store them in a secret manager, not in Git or an Android app.
- Enable TLS and set `hostname`/`proxy` correctly; do not run `start-dev` in production.
- Configure SMTP, email verification, password policy, brute-force lockout and MFA/passkeys.
- Use a dedicated database and Infinispan cache; back up the database before upgrades.
- Set `KC_HOSTNAME`, `KC_PROXY_HEADERS`, and a trusted reverse proxy; never expose the admin port
  publicly.
- Use organizations or groups deliberately; realm-per-tenant is simple but heavy at scale.

## Token lifetimes and refresh

| Token | Suggested | Notes |
|---|---|---|
| Access token | 5–15 min | Short enough that revocation is mostly unnecessary |
| Refresh token | 7–30 days, rotating | Rotate on use; detect reuse and revoke the family |
| ID token | Same as access | For the client's identity display, not API authorization |
| Service token | 5–15 min | Client credentials; no refresh token |

Refresh tokens for public clients must rotate. If a used refresh token is presented again, treat it
as compromise: revoke the token family and force re-login. Store refresh tokens in
Keystore-backed encrypted storage, never in plain SharedPreferences or logs.

## Logout and session termination

OIDC logout has three layers: clear the app's tokens, revoke the refresh token at the IdP, and end
the IdP session in the browser. Use the `end_session_endpoint` with `id_token_hint` and a registered
`post_logout_redirect_uri`. For "log out all devices", call the IdP's admin/revocation API or rotate
the user's session version. Do not rely on deleting the local token alone; a stolen refresh token
still works until expiry/rotation.

## Service-to-service identity

For internal calls, use one of:

- **Client credentials** with a confidential client per service and an audience for the callee. The
  callee still authorizes the service's roles/scopes; a valid token is not a superuser.
- **mTLS** with SPIFFE/SPIRE or a service mesh for workload identity; combine with a short-lived JWT
  for application-level claims.
- **Signed requests** (HMAC) only for legacy webhooks/simple integrations; they lack standard
  rotation and replay semantics.

Never forward the end user's token to another service unless the downstream service is designed to
act on that user's behalf and the audience includes it. Prefer a token exchange (RFC 8693) with
downscoped audience and scopes.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| 401 on every request | Issuer mismatch (trailing slash, http vs https), wrong JWKS URL | Log the expected/actual `iss`, compare discovery document |
| 401 only after key rotation | JWKS cached forever | TTL + refresh on unknown `kid` |
| 403 tenant mismatch | Header not equal to claim, or claim missing | Fix mapper; reject rather than fallback |
| User has role but policy denies | Role is a client role, policy reads realm roles (or vice versa) | Align claim path and mapper |
| Token works in Postman, not app | App sends ID token or wrong audience | Use access token; check `aud` |
| Refresh loop | Clock skew or refresh token rotation race | Server time sync; single-flight refresh in app |

## Android implementation checklist

- Use AppAuth-Android or the provider SDK; do not hand-roll crypto.
- Generate `state`, `nonce` and PKCE verifier with `SecureRandom`; keep them per attempt.
- Launch a Custom Tab, not a WebView; handle the redirect in a single activity.
- Validate the ID token's `iss`, `aud`, `exp`, `nonce` before showing the user as signed in.
- Store tokens with EncryptedSharedPreferences/Keystore; clear on logout and on refresh failure.
- Implement a single-flight token refresh; queue requests or fail fast, do not stampede the IdP.
- Handle `401` by refreshing once, then re-login; handle `403` without a refresh loop.
- Never log Authorization headers, tokens, codes or verifiers; redact in crash reporters.
- Test with a real device clock skewed by ±5 minutes and with airplane-mode transitions.

Next: [05-authorization-rbac-abac](05-authorization-rbac-abac.md).
