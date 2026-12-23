# Prioritized Expansion Backlog — 0.8.0 Audit

This backlog is intentionally a plan, not a claim that the items are implemented. Order follows user harm, release blocking risk, dependency centrality, and evidence leverage.

| Rank | Work item | Scope / deliverable | Depends on | Acceptance evidence | Class after completion |
|---:|---|---|---|---|---|
| 1 | P0 Android client contract slice | AppAuth/Credential Manager boundary, secure token store, Retrofit/OkHttp client, refresh/logout, tenant-aware API models | Backend OpenAPI/JWKS fixtures; one identity owner | Offline unit tests plus disposable live contract matrix; no secrets in APK | Runtime-verified for the tested slice |
| 2 | P0 production privacy and deletion gate | Permission/data inventory, redacted logging, cleartext denial, AI prompt/trace retention policy, account deletion orchestration | Product data map; backend deletion endpoints | Static checks + deletion propagation test + Play Data Safety/account deletion checklist | Tested-offline + runtime-verified where deployed |
| 3 | P0 billing and entitlements | Play Billing adapter, server purchase verification, webhook idempotency, entitlement cache, restore/grace/refund/revoke states | Backend identity/tenant contract; SKU catalog | License-test purchase and webhook replay matrix; client locked/unlocked UI tests | Runtime-verified in license-test environment |
| 4 | P0 release pipeline | Signed AAB, release build type, R8 mapping retention, dependency/license/SBOM report, Play preflight | Current SDK/AGP pins and signing policy | Reproducible AAB hash, static Play checks, secret-free artifact scan | Runtime-verified for CI environment |
| 5 | P1 offline-first core | Room/DataStore local source of truth, repository mappers, WorkManager queue, retry/backoff, conflict policy | API idempotency/version policy; encryption policy | Airplane-mode, process death, duplicate/reorder/conflict tests | Runtime-verified on emulator/device |
| 6 | P1 push/realtime | FCM registration/rotation, notification permission, deep-link/app-link routing, cursor reconnect, tenant-safe payload | Identity/client slice; backend realtime contract | Token rotation, revoked-user, offline delivery, reconnect, link-hijack tests | Runtime-verified |
| 7 | P1 AI job UX and controls | Streaming/polling job model, approval UI, cancellation, usage display, errors, retry/idempotency | Durable backend agent job and approval service | Contract/e2e tests for approval, cancel, timeout, budget, deletion | Runtime-verified |
| 8 | P1 performance proof | Baseline/startup profiles, Macrobenchmark journeys, startup/scroll/network metrics | Release pipeline; device/emulator runner | p50/p95 thresholds and before/after profile report | Runtime-verified |
| 9 | P1 operations and resilience | OTel correlation, crash/ANR, SLO dashboards, synthetic probes, backup/restore, migration/rollback | Deployed staging stack | 2x-peak load, restore RPO/RTO, rollback and alert tests | Runtime-verified |
| 10 | P2 device/form-factor matrix | Latest API, TalkBack, font scale, RTL, foldable, tablet, notification and auth flows | Items 1–6 | Device-farm/instrumented matrix with artifacts | Runtime-verified |
| 11 | P2 supply-chain/drift | Resolved dependency graph, SPDX SBOM, license notices, pin freshness, archive safety | Release pipeline | Repeatable report and blocking policy tests | Tested-offline + CI verified |
| 12 | P2 host adapters | Native loader fixtures for Manus/Claude/Codex/Cursor/OpenCode/Google AI Studio | Host-specific test environments | One representative Android workflow per host | Host runtime-verified |

## Suggested execution waves

### Wave A — launch blockers
Items 1–4. Do not call the product production-ready without these gates. Keep provider SDKs and secrets server-side; the Android module should depend only on the chosen public-client and API contracts.

### Wave B — reliable daily use
Items 5–7. This wave converts the reference architecture into a usable SaaS client under bad networks, revoked sessions, delayed events, and AI job latency.

### Wave C — measurable quality
Items 8–10. This wave turns guidance into release evidence: performance, operations, and device behavior.

### Wave D — maintainability and portability
Items 11–12. This wave protects future cumulative expansion and narrows host/runtime uncertainty.

## Stop conditions

Pause expansion and record a decision if: two identity owners appear; two systems of record are proposed; an AI tool can mutate customer data without exact-action approval; a retryable write lacks an idempotency key; a production build includes debug libraries; a deletion request cannot be traced across local, backend, object, vector, and observability stores; or a release claim lacks a reproducible artifact.
