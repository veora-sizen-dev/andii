# Android App Builder 0.8.0 Audit — Gap Matrix

**Audit date:** 2026-12-12 (Europe/Berlin)  
**Input:** `android-app-builder-expanded-0.7.0.skill`  
**Input SHA-256:** `35a3aa461a52eae7ea99c9df6d1426d4b75851a0b0e6998c7a64bbb31f`  
**Method:** selective retrieval; embedded `assets/source-archives/*` were inventoried as opaque payloads and not recursively ingested.

## Evidence classes

- **Implemented:** a package capability or artifact exists in the retained tree.
- **Documented-only:** guidance, templates, or source review exists, but the behavior was not executed here.
- **Tested-offline:** this audit or an inherited report executed a deterministic local check without external services.
- **Runtime-verified:** an inherited report records a live service/device/runtime result; it remains inherited evidence unless re-run in this environment.
- **Unverified:** no sufficient implementation or execution evidence was found.

## Target product decomposition

| Domain | Dependencies / contracts | Existing coverage | Primary production gap |
|---|---|---|---|
| Native Android shell | Kotlin, Compose, AGP/Gradle, target/compile SDK, manifest | Implemented; reference app and UI/UX pack | Release variant, signing, shrinking, latest-target validation are not current-session verified |
| Identity and session | OIDC/PKCE, Credential Manager, secure storage, deep links/app links | Backend PKCE/Keycloak documented and runtime-verified in inherited report; Android client absent | Token storage, refresh/revocation, app-link hijack resistance, passkeys/biometrics, logout semantics |
| SaaS API and tenancy | Versioned REST/OpenAPI, JWT/JWKS, RBAC/ABAC, tenant context, RLS | Backend reference service/RLS/Keycloak implemented; inherited runtime evidence | Android client contract tests, distributed persistence, HA, migration/restore, deployment evidence |
| AI gateway | Authenticated backend, provider SDKs, tenant filters, tool approval, budgets, trace redaction | Optional server-side adapters and offline safety examples implemented | Durable approvals, provider hard budgets, retention/deletion, streamed UX, abuse/cost controls under load |
| Offline/sync | Room/DataStore, repository source-of-truth, WorkManager, conflict/idempotency contract | UI fake repository and backend idempotency guidance | No real local database, queue/reconciliation, conflict policy, encrypted cache, airplane-mode tests |
| Notifications/realtime | FCM, WebSocket/SSE, short-lived tickets, cursor/reconnect | Backend realtime design documented; no Android client | Permission UX, notification routing, token rotation, reconnect/offline delivery, tenant-safe payloads |
| Billing/entitlements | Google Play Billing, server-side purchase verification, entitlement API, webhooks | Explicitly out of scope in backend limitations | No subscription state machine, restore/refund/grace-period handling, entitlement cache, test evidence |
| Privacy/security | Data Safety, account deletion, consent, minimised permissions, cleartext denial, logging policy | General security guidance and backend controls | Play disclosures, deletion workflow, Android network/security checks, PII log scan, threat model for AI data |
| Release/operations | AAB, signing, R8, baseline/startup profiles, crash/ANR, SLOs, SBOM, staged rollout | Baseline-profile guidance only; backend observability guidance | No release pipeline, profile capture, device-farm/instrumented evidence, crash/ANR or rollout gates |
| Accessibility/localisation | Material 3, ATF, RTL, font scale, semantics | Strong tested-offline UI/UX evidence: 42 JVM tests, 7 screenshots | Device/TalkBack and broader product-flow verification; generated app integration remains unverified |
| Evaluation/continuity | claim ledger, acceptance gates, provenance, drift checks | Strong manifests/reports and 0.7 handoff | No production-readiness rubric/evals for Android↔SaaS↔AI end-to-end behavior |

## Prioritized gap matrix

| ID | Priority | Gap / risk | Evidence anchor | Status now | Closure evidence required |
|---|---:|---|---|---|---|
| G-01 | P0 | Play target API and release compliance drift | `VALIDATION-REPORT.md:3-5`; official Play target requirements: https://support.google.com/googleplay/android-developer/answer/11926878?hl=en | Documented-only / unverified current target | Build a release AAB against the current required target, run Play pre-launch/static checks, record versions |
| G-02 | P0 | Android client does not exercise PKCE, refresh, retry, idempotency, or tenant boundaries | `references/backend/18-limitations.md` Android client row and security limitations | Unverified | Add a minimal authenticated Android client and contract/e2e tests against disposable backend fixtures |
| G-03 | P0 | Sensitive data, AI prompts, logs, and deletion lifecycle lack an Android/Play evidence gate | Official core quality: https://developer.android.com/docs/quality-guidelines/core-app-quality; backend limitations billing/privacy rows | Documented-only | Permission/data inventory, redacted-log test, Data Safety/account-deletion checklist, deletion propagation evidence |
| G-04 | P0 | Billing/entitlement lifecycle absent | `references/backend/18-limitations.md` billing row | Unverified | Play Billing test purchase, server verification/webhook replay tests, grace/refund/revoke/restore matrix |
| G-05 | P1 | Offline-first data source, sync queue, conflicts, and background work absent | Official offline-first guidance: https://developer.android.com/topic/architecture/data-layer/offline-first | Documented-only at best | Room/DataStore repository, WorkManager constraints, deterministic conflict cases, airplane-mode and restart tests |
| G-06 | P1 | Release performance evidence absent | `references/ui-ux/09-performance.md`, `references/ui-ux/16-limitations.md`; baseline profiles: https://developer.android.com/topic/performance/baselineprofiles/overview | Guidance only | Macrobenchmark + baseline/startup profile capture and release comparison with p50/p95 startup/interaction metrics |
| G-07 | P1 | Push/realtime Android integration absent | Backend eval BE-009; `references/backend/18-limitations.md` Android client row | Documented-only backend design | FCM token lifecycle, notification permission/deep-link routing, cursor reconnect and tenant isolation tests |
| G-08 | P1 | AI production controls are local/demo-level in places | `EVOLUTION.md:28-30`; `references/agent-intelligence/README.md:45-48` | Tested-offline / documented-only | Durable tenant-bound approval service, hard provider budgets, retention/deletion, redacted traces, abuse/load tests |
| G-09 | P1 | Deployment/DR/supply-chain claims are templates, not executed | `references/backend/18-limitations.md` operational/security tables | Documented-only | Image/SBOM scan, staging deploy, backup/restore drill, rollback/HA/observability evidence |
| G-10 | P2 | Device-level accessibility, new API behavior, and form-factor coverage incomplete | `references/ui-ux/16-limitations.md` | Tested-offline UI subset; device unverified | Instrumented/device-farm checks for TalkBack, latest API, foldable/posture, notification and auth flows |
| G-11 | P2 | Dependency/version drift and transitive license/SBOM closure incomplete | `references/dependency-map.json`, `references/license-version-index.json`, `EXPANSION-ROADMAP.md:23-28` | Implemented index / unverified closure | Resolve lockfiles, generate SPDX SBOM, compare pins to release policy, review notices |
| G-12 | P2 | Host portability is mostly metadata-level | `references/compatibility-matrix.json:73-75` | Documented-only / adapter-needed | Native discovery/loading plus one representative Android workflow per advertised host |

## Current audit assessment

This is a gap assessment, not a product quality score. The package is strong as a provenance-aware design/reference skill, with substantial offline tooling and inherited backend runtime evidence. It is **not yet evidenced as a production-ready Global AI SaaS Android application builder** because P0 gaps remain unverified. No 95/100 claim is made. The measurable acceptance rubric is in `audit/ACCEPTANCE-RUBRIC-0.8.0.md`.

## Research anchors

1. Android Core App Quality, including target/compile SDK, production-build quality, privacy, permissions, component export, and network security: https://developer.android.com/docs/quality-guidelines/core-app-quality
2. Google Play target API requirements captured on 2026-12-12: https://support.google.com/googleplay/android-developer/answer/11926878?hl=en
3. Android offline-first architecture, local source of truth, repositories, and WorkManager synchronization: https://developer.android.com/topic/architecture/data-layer/offline-first
4. Android Baseline Profiles, startup profiles, Macrobenchmark, and release obfuscation requirements: https://developer.android.com/topic/performance/baselineprofiles/overview
