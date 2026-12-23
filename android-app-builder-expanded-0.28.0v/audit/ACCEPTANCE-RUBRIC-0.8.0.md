# 0.8.0 Acceptance Rubric — Global AI SaaS Android Native Application

A score is earned only from attached evidence. “Documented” does not earn runtime points. A claim may be **implemented**, **tested-offline**, **runtime-verified**, or **unverified**; the highest applicable evidence class must be recorded per criterion.

## Scoring model (100 points)

| Domain | Weight | Pass rule |
|---|---:|---|
| A. Native Android architecture and UX | 15 | Modular Compose app, state/repository contracts, adaptive/accessibility/localisation tests; device gaps explicitly covered |
| B. Identity, tenancy, and API contracts | 15 | PKCE/session lifecycle, strict token validation, tenant isolation, versioning, retry/idempotency, Android↔backend contract tests |
| C. Offline, sync, and lifecycle resilience | 10 | Local source of truth, durable work, conflict/retry policy, process-death and airplane-mode evidence |
| D. AI safety and product integration | 15 | Server-side providers, tenant filtering, approval/allowlist, hard budgets, redaction, durable job lifecycle, safe Android states |
| E. Privacy, security, and trust | 15 | Least permissions, secure storage, cleartext denial, log redaction, deletion propagation, threat model, abuse/security tests |
| F. Billing and entitlement correctness | 10 | Play purchase verification, replay-safe webhooks, restore/refund/grace/revoke, offline cache and server authority |
| G. Release, performance, and operations | 15 | Signed/minified AAB, current target SDK, SBOM, baseline/macrobenchmark metrics, crash/ANR, SLO/backup/rollback/load evidence |
| H. Provenance, evaluation, and continuity | 5 | Every claim linked to artifact/source, machine-readable status, preservation verifier, reproducible eval suite, handoff |

## Criterion-level points

### A — 15 points

- 3: Architecture and module boundaries compile in a clean environment.
- 3: UI state/effects/repository contract tests cover loading/empty/error/content.
- 3: Accessibility: semantics, target sizes, TalkBack/device check, font scale.
- 3: Adaptive/RTL/localisation evidence on representative phone/tablet/foldable states.
- 3: Navigation, deep-link routing, process death, and back behavior are tested.

### B — 15 points

- 4: Authorization-code + S256 PKCE, secure refresh/revoke/logout, app-link validation.
- 3: Strict issuer/audience/algorithm/JWKS and tenant claim enforcement.
- 3: Versioned OpenAPI contract with 401/403/409/429/error and pagination semantics.
- 3: Idempotent retryable writes and client retry/backoff tests.
- 2: Android client contract/e2e matrix against a disposable authenticated backend.

### C — 10 points

- 3: Room/DataStore local source of truth; no UI direct network reads.
- 3: WorkManager constraints, durable queue, retry/backoff, connectivity recovery.
- 2: Conflict/ordering/idempotency policy with deterministic tests.
- 2: Airplane-mode, restart, upgrade/migration, and cache encryption evidence.

### D — 15 points

- 3: Provider SDKs/credentials/prompts with sensitive data remain server-side.
- 3: Tenant-filter-before-retrieval and bounded documents/turns/tokens/timeouts.
- 3: Tool allowlist plus exact-action human approval that the model cannot self-approve.
- 3: Durable job/approval/cancel/resume contract with audit and deletion.
- 3: Android streaming/loading/error/cost/approval UI tests and abuse limits.

### E — 15 points

- 3: Permission minimisation, rationale, denial degradation, explicit exported components.
- 3: Internal storage/secure credential handling, no sensitive logs, cleartext disabled.
- 3: Data inventory, consent/retention, Data Safety and account-deletion evidence.
- 3: Threat model plus SAST/DAST/fuzz/dependency/image/secret scans with reviewed findings.
- 3: Backup/restore, key rotation, incident/audit trail, and cross-tenant negative tests.

### F — 10 points

- 2: SKU/plan model and server-owned entitlement state.
- 3: Purchase-token verification and replay-safe webhook processing.
- 2: Restore, grace period, refund/revoke, subscription renewal and offline cache behavior.
- 2: License-test evidence across locked/unlocked/expired/revoked accounts.
- 1: Clear UX and privacy/support handling for billing failures.

### G — 15 points

- 3: Reproducible signed AAB; minified release; mapping/secrets/artifact retention.
- 2: Current target/compile SDK and Play preflight checks for the selected form factors.
- 3: Baseline/startup profiles and Macrobenchmark p50/p95 thresholds.
- 3: Crash/ANR, metrics/traces/log redaction, SLOs, synthetic probes.
- 2: Load at 2× expected peak and measured DB/queue/resource saturation.
- 2: Backup/restore, migration, rollback, HA/deployment and SBOM/license evidence.

### H — 5 points

- 1: Every capability claim has a path/source, version/date, and evidence class.
- 1: Existing files/source archives preservation verified byte-for-byte.
- 1: Offline evaluation suite covers P0 contracts and negative cases.
- 1: Drift/license/archive safety checks are reproducible.
- 1: Handoff/evolution/manifest records current state and next gates.

## Gating rules

A total score cannot be called “production-ready” unless: (1) all P0 gaps G-01 through G-04 have runtime evidence; (2) domains B, D, E, F, and G each score at least 70% of their weight; (3) no unresolved critical security, cross-tenant, deletion, billing-authority, or signing finding remains; and (4) a signed release artifact and rollback plan exist.

## Current status

**Score not calculated for the uploaded 0.7.0 package.** The package contains inherited high scores for narrower UI/UX and backend packs, but those are not transferable to this broader target. The audit records the rubric and evidence boundary first; a later execution cycle may score it.
