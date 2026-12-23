# 0.9.0 Measurable Acceptance Rubric — Global AI SaaS Android Native Application

Points are earned only from attached evidence. Documentation can define a test but cannot earn runtime points. The score is **not calculated** for this audit.

| Domain | Weight | Required measurable evidence |
|---|---:|---|
| A. Native architecture and UX | 15 | clean compile; state/repository tests; accessibility/device checks; adaptive/RTL/localisation; navigation/deep links/process death |
| B. Identity, tenancy and API | 15 | PKCE/session lifecycle; strict JWT; OpenAPI errors/pagination; idempotent retries; Android↔backend contract matrix |
| C. Offline/sync/lifecycle | 10 | local source of truth; durable work; conflict policy; airplane-mode/restart/migration/encryption evidence |
| D. AI safety/integration | 15 | server-side providers; pre-retrieval tenant filter; bounds; allowlist/exact approval; durable job lifecycle; safe UX |
| E. Privacy/security/trust | 15 | least permissions; secure storage; cleartext deny; log redaction; deletion/Data Safety; threat model; security scans; backup/key rotation |
| F. Billing/entitlements | 10 | server-owned SKU state; token verification; replay-safe webhooks; restore/grace/refund/revoke; license-test matrix |
| G. Release/performance/operations | 15 | reproducible signed minified AAB; current target; SBOM; profiles/benchmarks; crash/ANR/SLO; 2x peak; DR/rollback |
| H. Provenance/evaluation/continuity | 5 | claim paths/dates/classes; byte preservation; offline negative evals; drift/license/archive checks; handoff |

## Criterion points

### A — 15

- 3 clean modular release-like compile.
- 3 loading/empty/error/content state and repository tests.
- 3 semantics, 48dp targets, TalkBack/device, font-scale evidence.
- 3 phone/tablet/foldable or explicitly scoped form-factor evidence, RTL/localisation.
- 3 navigation, deep-link validation, process death and back behavior.

### B — 15

- 4 PKCE, secure refresh/revoke/logout and app-link hijack resistance.
- 3 issuer/audience/algorithm/JWKS and tenant claim enforcement.
- 3 versioned API contract including 401/403/409/429 and pagination.
- 3 idempotency/retry/backoff tests including duplicate and reordered delivery.
- 2 authenticated Android↔backend live/disposable matrix.

### C — 10

- 3 Room/DataStore source of truth; UI never reads network directly.
- 3 WorkManager constraints, durable queue, retry/backoff and recovery.
- 2 deterministic conflict/ordering/idempotency cases.
- 2 airplane-mode, restart, migration and cache-encryption evidence.

### D — 15

- 3 server-only providers/credentials/sensitive prompts.
- 3 tenant-filter-before-retrieval and turn/token/document/time bounds.
- 3 allowlisted tools with exact human approval that the model cannot self-approve.
- 3 durable approval/job/cancel/resume/audit/deletion contract.
- 3 Android streaming/loading/error/cost/approval UX plus abuse limits.

### E — 15

- 3 least permissions, rationale/denial degradation, explicit exports.
- 3 secure storage, cleartext denial, no sensitive logs, rotation.
- 3 data inventory, consent/retention, Data Safety and account deletion.
- 3 threat model plus SAST/DAST/fuzz/dependency/image/secret scan with reviewed findings.
- 3 backup/restore, incident/audit trail and cross-tenant negative tests.

### F — 10

- 2 SKU/plan model and backend authority.
- 3 purchase verification and replay-safe webhook state machine.
- 2 restore, grace, refund, revoke, renewal and offline cache.
- 2 license-test locked/unlocked/expired/revoked evidence.
- 1 comprehensible billing failure/support/privacy UX.

### G — 15

- 3 reproducible signed AAB, minified release, mapping/secrets/artifact retention.
- 2 current target/compile SDK and Play preflight.
- 3 baseline/startup profiles and Macrobenchmark p50/p95 thresholds.
- 3 crash/ANR, traces/metrics/log redaction and SLO probes.
- 2 measured 2x peak load and resource saturation.
- 2 backup/restore, migration, rollback, HA/deployment and SBOM/license report.

### H — 5

- 1 every claim has path/source, version/date and evidence class.
- 1 original members/source archives preserved byte-for-byte.
- 1 offline suite covers P0 and negative cases.
- 1 repeatable drift/license/archive safety checks.
- 1 current manifest/evolution/handoff continuity.

## Gating rules

A score cannot be called production-ready unless G-01 through G-04 all have runtime evidence; B, D, E, F and G each reach at least 70% of their weight; no critical cross-tenant, deletion, billing-authority, signing or supply-chain finding remains; and a signed release artifact plus rollback plan exist. Until then, report “score not calculated”.
