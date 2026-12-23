# Secure session handling for Android SaaS

Treat the backend's verified identity and tenant claims as authoritative. A tenant header is a routing hint, never an authorization decision. The server must re-check tenant membership and permissions for every protected operation.

## Session contract

```kotlin
@JvmInline value class AccessToken(val value: String)
@JvmInline value class TenantId(val value: String)

data class Session(
    val userId: String,
    val tenantId: TenantId,
    val expiresAtEpochSeconds: Long,
)

interface SessionStore {
    val session: Flow<Session?>
    suspend fun accessToken(): AccessToken?
    suspend fun save(session: Session, refreshToken: String)
    suspend fun clear()
}
```

Use short-lived access tokens in memory where practical. Persist only the minimum refresh/session material, encrypted using Android Keystore-backed storage (for example, an encrypted preferences implementation chosen and pinned by the host project). Never log tokens, refresh tokens, authorization headers, cookies, or raw backend error bodies. Do not place secrets in `BuildConfig`, resources, source control, or the APK.

## Refresh and logout policy

- Serialize refresh attempts with a `Mutex`; retry once after a 401, then fail closed.
- On refresh-token rejection, clear local credentials, cancel authenticated work, and navigate to sign-in.
- Scope Room queries and pending writes by immutable tenant/user identifiers. On account switch, clear or partition cached data before exposing the new tenant.
- Use TLS, network security configuration appropriate to the environment, certificate pinning only with an operational rotation plan, and no cleartext production traffic.
- Redact PII in logs and map server errors to user-safe messages. Preserve correlation/request IDs for support without exposing internal details.

## Hilt boundary

Use `@HiltAndroidApp`, `@AndroidEntryPoint`, constructor injection, `@HiltViewModel`, and `@InstallIn` modules. Prefer interface bindings for repositories and session stores so tests can replace production implementations. WorkManager workers should receive dependencies through Hilt's supported worker integration rather than a service locator.

## Security tests

At minimum test: missing/expired token, refresh serialization, 401-to-refresh behavior, refresh rejection, tenant mismatch, logout clearing, no-token request, redacted logging, and encrypted-store migration. These are negative tests; a happy-path login test alone is insufficient.
