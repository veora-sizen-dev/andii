# Prioritized Expansion Backlog — 0.9.0

This is an additive, evidence-first backlog. A work item is complete only when its closure artifact exists and its claim ledger status is upgraded by evidence.

| Rank | Item | Deliverable | Depends on | Acceptance evidence | Priority |
|---:|---|---|---|---|---:|
| 1 | Android identity slice | public-client PKCE, secure token/session store, app links, refresh/revoke/logout, tenant-aware API client | one IdP and OpenAPI/JWKS fixtures | Android unit + disposable live contract matrix; no secrets in APK | P0 |
| 2 | Privacy/deletion gate | data inventory, permission rationale, redacted logging, deletion orchestrator and audit trace | product data map and backend deletion contract | static checks + deletion propagation across local/backend/vector/traces | P0 |
| 3 | Billing/entitlements | Play Billing adapter, server verification, webhook state machine, cache/restore | SKU model and backend authority | license-test purchase, replay, grace/refund/revoke/restore matrix | P0 |
| 4 | Release gate | signed/minified AAB, R8 mapping, current target SDK, artifact attestations | CI signing policy and selected form factors | reproducible artifact, Play preflight, secret/debug dependency scan | P0 |
| 5 | Offline-first core | Room/DataStore, WorkManager queue, conflict policy, encrypted cache | idempotency/version contract | airplane-mode, restart, process death, migration and conflict tests | P1 |
| 6 | AI production boundary | durable approvals, provider hard budgets, job cancel/resume, redacted traces | backend persistence/queue and actor binding | approval replay/expiry/tenant negative tests; bounded cost/load results | P1 |
| 7 | Push/realtime | FCM rotation, permission UX, authenticated stream, cursor recovery | identity slice and event contract | revoked-user, reconnect, duplicate/out-of-order, tenant payload tests | P1 |
| 8 | Performance/operations | baseline/startup profile, Macrobenchmark, crash/ANR, OTel/SLO, DR runbook | release build and staging | p50/p95 thresholds, 2x peak, restore RPO/RTO, rollback evidence | P1 |
| 9 | Supply-chain gate | resolved dependency graph, SPDX/CycloneDX SBOM, OSV/Trivy scans, Scorecard mapping | release artifacts and CI | pinned tool/database versions, reviewed findings, license policy, drift report | P2 |
| 10 | Device and host matrix | API/current device, TalkBack, RTL, foldable/tablet and representative host runs | items 1–8 | instrumented/device-farm artifacts and host-specific evidence | P2 |

### Stop conditions

Stop and record a decision if a second identity owner or system of record appears; a retryable write lacks idempotency; AI tools can mutate data without exact-action approval; deletion cannot be traced across derived stores; release signing is not reproducible; or a security/supply-chain critical finding is unreviewed.
