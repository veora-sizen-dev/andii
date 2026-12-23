# Offline-first data and sync conflict policy

For user-visible application data, Room is the local single source of truth. The UI observes Room-backed repository flows; network responses are persisted in a transaction and then become visible through the same flow. Network is a synchronizer, not a second UI state store.

## Recommended write model

1. Validate the intent locally.
2. Apply an optimistic local mutation with `pendingOperationId`, `updatedAt`, `baseRevision`, and `syncState = PENDING`.
3. Enqueue unique WorkManager sync work with network and tenant/session constraints.
4. Send idempotency key plus base revision to the backend.
5. On success, atomically mark the operation applied and store server revision.
6. On conflict, persist a conflict record and expose a deterministic resolution UI; do not silently overwrite user data.

## Conflict policy matrix

| Data type | Default policy | Rationale | User action |
|---|---|---|---|
| Append-only event | Idempotent merge by event ID | Duplicate delivery is safe | None unless rejected |
| Toggle/star/read flag | Last-write-wins using server revision | Low-risk preference | Retry or accept server value |
| Editable text/title | Server revision check, then explicit merge | Avoid lost edits | Keep local, keep remote, or manual merge |
| Membership/entitlement | Server authoritative | Security/billing-sensitive | Refresh; never local override |
| Ordered collection | Stable item IDs + fractional/order revision | Concurrent reorder is ambiguous | Show conflict resolution |
| Delete vs update | Tombstone with revision | Prevent resurrection | Confirm restore or delete |

Never use device wall-clock time alone as a conflict winner. Prefer server revisions, ETags, or a monotonic version. If the backend cannot provide one, document the weaker policy and its data-loss risk.

## WorkManager rules

- Use unique work per tenant and sync domain, with `ExistingWorkPolicy.KEEP` for coalesced refresh or `APPEND_OR_REPLACE` only when ordering is intentional.
- Require `NetworkType.CONNECTED`; add charging/battery constraints only for expensive bulk work.
- Make workers idempotent and bounded. Return `Result.retry()` only for transient failures with backoff; use `Result.failure()` for permanent auth/schema failures.
- Re-check session and tenant before every batch. Do not run authenticated work after logout.
- Record attempt count, last error category, and next retry time locally for support and UI diagnostics.

## State mapping

The feature state distinguishes initial loading, cached content, refreshing, stale/offline content, empty, error-without-cache, and conflict. Refresh failures must not erase valid cached content. An empty state is not an error state.
