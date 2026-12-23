# Android App Builder 0.9.0 — Evidence-Linked Gap Matrix

**Audit date:** 2026-12-12 (Europe/Berlin)  
**Input:** `android-app-builder-expanded-0.8.0.skill`  
**Input SHA-256:** `ea0df3393e5ee2a318071d9079ac88e4c25ca15e03b911b19e7db33985147d64`  
**Method:** selective retrieval; embedded archives were listed and treated as opaque provenance inputs; no broad SDK install or expensive build.

## Evidence classes

- **Implemented:** an artifact, workflow, or interface exists in the retained tree.
- **Documented-only:** guidance/templates/source review exist, but the behavior was not executed in this audit.
- **Tested-offline:** a deterministic local check ran without live device, provider, or deployed-service dependence.
- **Runtime-verified:** an attached report records a live service/device/runtime result; inherited evidence remains scoped to that report.
- **Unverified:** no sufficient implementation or execution evidence was found.

## Target domain and dependency map

| Domain | Depends on | Baseline evidence | 0.9.0 assessment | Missing production proof |
|---|---|---|---|---|
| Native Android shell | Kotlin, Compose, Gradle/AGP, SDK, manifest | UI reference build/tests in `VALIDATION-REPORT.md:10-47` | Runtime-verified for reference slice; not the target product | clean release AAB, current target API, signing, shrinker and device matrix |
| Identity/session | OIDC, PKCE, app links, secure storage, revocation | Keycloak/backend evidence in `VALIDATION-REPORT.md:133-170`; Android client absent | Backend runtime-verified; client unverified | Android PKCE/refresh/logout/deep-link and revoked-session tests |
| API/tenancy | OpenAPI, JWT/JWKS, RBAC/ABAC, idempotency, RLS | Backend evidence and negative tests; `references/backend/18-limitations.md:11-20` | Backend slice runtime-verified; cross-stack client contract unverified | durable persistence, migration/restore, Android contract matrix |
| AI gateway | authenticated API, retrieval filters, tool approval, budgets, trace redaction | `references/agent-intelligence/security.md:7-23` and offline examples | Server-side safety is documented; local guards tested offline | durable approval, hard provider quotas, deletion, abuse/load evidence |
| Offline/sync | Room/DataStore, repository source of truth, WorkManager | `audit/GAP-MATRIX-0.8.0.md:24` and official offline-first guidance | Documented-only | process-death, conflict, retry, encryption and airplane-mode tests |
| Push/realtime | FCM, authenticated stream, cursor/reconnect | backend design only | Documented-only | token rotation, tenant-safe payloads, reconnect and permission UX |
| Billing/entitlements | Play Billing, server verification, replay-safe webhooks | explicitly absent in `references/backend/18-limitations.md:36` | Unverified | license-test purchase, restore/refund/grace/revoke matrix |
| Privacy/security | permission/data inventory, cleartext denial, deletion, logs, threat model | general rules; reference manifest has no network security config (`assets/ui-ux/reference-app/app/src/main/AndroidManifest.xml:2-24`) | Documented-only, with concrete reference-app gap | deletion propagation, Data Safety, PII-log scan, DAST/fuzz/dependency/image/secret scans |
| Release/operations | signed AAB, R8, profiles, crash/ANR, SLO, DR, SBOM | release guidance; `app/build.gradle.kts:27-30` disables minification | Documented-only/unverified | reproducible signed artifact, performance, rollout, restore/rollback and supply-chain gates |
| Accessibility/localisation | Compose semantics, ATF, RTL, font scale, adaptive UI | 42 JVM tests and 7 screenshots in `VALIDATION-REPORT.md:18-47` | Tested-offline/runtime evidence for reference slice | TalkBack/device and target-product journey coverage |
| Provenance/continuity | manifests, claim ledger, preservation, evals | 0.8 audit artifacts and this cycle | Implemented + tested-offline after packaging | repeatable drift/license/archive checks in CI |

## Prioritized gaps

| ID | Priority | Gap / risk | Evidence anchor | Current status | Closure evidence |
|---|---:|---|---|---|---|
| G-01 | P0 | Android client auth/session boundary absent | `references/backend/18-limitations.md:28,72-73`; `audit/DEPENDENCY-DECISION-REGISTER-0.9.0.md:D-02` | Unverified | disposable IdP/backend + Android PKCE, refresh, logout, app-link and tenant-negative matrix |
| G-02 | P0 | Billing authority and entitlement lifecycle absent | `references/backend/18-limitations.md:36`; `audit/ACCEPTANCE-RUBRIC-0.9.0.md:F` | Unverified | Play license-test purchases plus server verification/webhook replay, restore, refund, grace, revoke |
| G-03 | P0 | Privacy/deletion/AI-data lifecycle lacks execution evidence | `references/agent-intelligence/security.md:21-23`; core quality source below | Documented-only | data inventory, deletion trace across cache/backend/vector/traces, Data Safety/account deletion review |
| G-04 | P0 | Release compliance/signing/shrinking not proven | `assets/ui-ux/reference-app/app/build.gradle.kts:27-30`; Play target source below | Unverified | current target SDK, signed minified AAB, mapping retention, Play preflight and artifact scan |
| G-05 | P1 | Offline source-of-truth and sync absent | `audit/DEPENDENCY-DECISION-REGISTER-0.9.0.md:D-05` | Documented-only | Room/DataStore + WorkManager, process death, conflict/retry and airplane-mode evidence |
| G-06 | P1 | AI approvals and budgets are local/demo controls | `references/agent-intelligence/security.md:11-19` | Tested-offline/documented-only | durable actor/resource-bound approval, hard provider quotas, bounded job lifecycle, abuse/load tests |
| G-07 | P1 | Push/realtime client integration absent | `audit/GAP-MATRIX-0.8.0.md:25` | Documented-only | FCM rotation, permission UX, authenticated reconnect/cursor and tenant isolation tests |
| G-08 | P1 | Performance/operations evidence absent | `references/ui-ux/09-performance.md:58-71`; backend limitations `75-81` | Documented-only | Macrobenchmark/profile thresholds, crash/ANR, SLO, 2x peak load, backup/restore/rollback |
| G-09 | P2 | Dependency/SBOM/license closure is static | `references/dependency-map.json:74-76`; `references/license-version-index.json` | Implemented index; unverified resolution | resolved graph, SPDX/CycloneDX SBOM, OSV/Trivy findings, license policy and drift report |
| G-10 | P2 | Supply-chain assurance is not wired to the package | scoped sources: Scorecard, OSV-Scanner, Syft, Trivy | Documented research only | CI policy maps tools to artifacts and records pinned tool/database versions and findings |
| G-11 | P2 | Device/form-factor and host portability incomplete | `references/ui-ux/16-limitations.md`; `references/compatibility-matrix.json` | Tested-offline UI subset/documented portability | instrumented/device-farm and representative host workflow evidence |

## Current assessment

This is an audit baseline, not a production-readiness score. The package is a strong provenance-aware Android/SaaS/AI reference skill with inherited runtime-verified slices and tested-offline tooling. It is **not evidenced as a production-ready Global AI SaaS Android application builder** while G-01 through G-04 remain unverified. No 95/100 claim is made.

## Research anchors

- Agent Skills specification: <https://agentskills.io/specification>
- Android Core App Quality: <https://developer.android.com/docs/quality-guidelines/core-app-quality>
- Google Play target API requirements: <https://support.google.com/googleplay/android-developer/answer/11926878?hl=en>
- Android offline-first architecture: <https://developer.android.com/topic/architecture/data-layer/offline-first>
- Baseline Profiles: <https://developer.android.com/topic/performance/baselineprofiles/overview>
- OpenSSF Scorecard: <https://github.com/ossf/scorecard>
- OSV-Scanner: <https://github.com/google/osv-scanner>
- Syft: <https://github.com/anchore/syft>
- Trivy: <https://github.com/aquasecurity/trivy>
