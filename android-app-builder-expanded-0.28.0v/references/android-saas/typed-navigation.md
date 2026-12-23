# Typed Navigation 3 and deep links

Use serializable `NavKey` data classes. Route arguments belong in the key when they define the destination; transient selection or scroll state belongs in `SavedStateHandle`/`rememberSaveable`. Keep top-level tab switching as replacement, not unbounded stack growth.

```kotlin
@Serializable
data class AccountKey(val tenant: String, val accountId: String) : NavKey

fun Uri.toAccountKey(): AccountKey? {
    if (scheme != "threadline" || host != "accounts") return null
    val tenant = getQueryParameter("tenant") ?: return null
    val id = lastPathSegment ?: return null
    if (tenant.length > 80 || id.length > 120) return null
    return AccountKey(tenant = tenant, accountId = id)
}
```

Validate deep-link arguments before mutating the back stack. Build synthetic parent entries so Back behaves as if the user navigated normally. Unknown or unauthorized IDs resolve to a safe parent/error destination, not a crash. Do not pass access tokens or sensitive PII in URIs.

For each feature, expose a small API such as `FeatureKey`, `FeatureEntry`, and `registerFeatureEntries()`. The app owns the back stack and cross-feature navigation policy. A feature may emit a typed navigation effect, but should not own the global `NavBackStack`.

Test: round-trip serialization, malformed URI, missing tenant, oversized arguments, unauthorized destination, process-death restoration, top-level tab replacement, and predictive-back behavior.
