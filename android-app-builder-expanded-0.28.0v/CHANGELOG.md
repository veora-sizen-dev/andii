## [0.28.0] — 2026-12-23 — Deferred-tier scaffolders + language pin refresh (Y-01..02)

### Added
- Y-01 dotnet-maui-scaffolder: .NET MAUI scaffold plan (CommunityToolkit.Mvvm, targets, secure-storage rule) on .NET 10 LTS floor (SDK 10.0.405 verified; .NET 9/8 EOL 2026-11-10 rejected). Closes MAUI Build=none.
- Y-02 capacitor-scaffolder: Capacitor scaffold plan (cap add/sync, H-03 token-free bridge gate) pinned to 8.7.2 Latest stable (9.x line review-only via ADR). Closes Capacitor Build=none.
- Language pins refreshed to verified stables: Kotlin 2.5.0, Swift 6.4.4, Dart 3.14.4 (Flutter 3.50.4), C#/.NET 10 LTS, Node 22 (values only; no pack removed).

### Fixed
- tests/skills/build/test_artifact_packager.py: placeholder fixtures replaced with real contract inputs (pre-existing failure exposed by explicit-file full run; skill behavior unchanged).

### Rejected / deferred
- Capacitor 9.x pin (72, review-only), .NET 11 pin (65, review-only). Live builds Not tested (no dotnet/macOS/Xcode here).

### Boundary
386 tests pass by explicit-file run (113 test files); directory collection in this sandbox under-collects (252 vs 386) — anomaly recorded, explicit run is the evidence. Both validators READY (96 skills). Zero loss vs 0.27.

## [0.27.0] — 2026-12-23 — Four-axis expansion (X-01..15)

### Added
- Android: android-hilt-di-wiring, android-data-layer-designer (Room/DataStore/WorkManager), android-release-performance (R8/Baseline Profiles/AAB), android-version-compat-matrix (Kotlin 2.5.0 / Compose 1.13.1 / AGP 9.0.1 verified stables; engine floors are conservative minima — see SOURCES.md).
- iOS: ios-swift-concurrency-auditor, ios-privacy-storage-release (PrivacyInfo/Keychain/TestFlight), ios-storekit-entitlement-designer.
- Hybrid: hybrid-framework-decision-recorder, kmp-shared-core-designer.
- SaaS: saas-multitenancy-rbac-designer, saas-billing-stripe-designer, saas-api-versioning-i18n, saas-privacy-gdpr-180707 (GDPR + Algeria Law 18-07), saas-backup-observability.
- Shared: shared-cicd-security-release (unified gates + staged rollout).
- Structure: references/{android,ios,hybrid,saas,shared}/README.md, SOURCES.md, STATE.md, audit/GAP-MATRIX-0.27.0.md, audit/RESEARCH-0.27.0.md (100-pt scoring).

### Rejected / deferred
- Supabase/Firebase bundled backends scored 70/68 (review band) — recorded in SOURCES.md, not integrated. No capability deleted, shortened, or renamed (accumulation rule); zero loss vs 0.26.

### Correction note (2026-12-23, official-source re-verification)
- Frontmatter name corrected to fixed `android-app-builder-expanded` (was `android-app-builder`); old name kept as alias note. No capability removed.
- Version pins corrected against official pages opened 2026-12-23: Kotlin 2.5.0, Compose 1.13.1, AGP 9.0.1 stable (9.6 alpha not pinned), Flutter 3.50.4/Dart 3.14.4, RN 0.89, Firebase BoM 35.3.0, Supabase CLI v3.8.0 stable, Swift 6.4.4, OWASP MASVS CC-BY-4.0 (numeric version not stated on official landing page).

### Boundary
258 tests pass; both validators READY (94 skills). iOS live builds Not tested (macOS+Xcode required); Android/Flutter live builds dry-run verified only (no SDKs in sandbox).

## [0.26.0] — 2026-12-23 — Evolution Cycle 2 (P-24-16..30)

### Added
- 15 skills: dart-analyze-gate, flutter/rn test runners, golden-snapshot-multi, a11y-audit-multi, device-matrix-planner, pinning-multiplatform, secure-storage-adapters, webview-hardening-kit, plugin-supply-chain-auditor, entitlement-billing-verifier, flutter/eas/deferred release lanes, ota-update-governance.
- All 30 Phase-4 capabilities now implemented (Cycles 1-2); `.evolution/` backlog of approved items cleared.

### Boundary
219 tests pass; both validators READY (79 skills). Live dart/flutter/rn execution unverified-live (toolchains absent); dry-run plans verified. 0.25 files: 0 missing; changed = shared engine (additive), validator, INDEX, depmap, evolution state, continuity docs.

## [0.25.0] — 2026-12-23 — Evolution Cycle 1 (P-24-01..15)

### Added
- 15 skills: flutter/rn scaffolders, framework-picker-wizard, migration-path-planner, store-compliance-checker, platform-channel-designer, kmp-export-surface-freezer, design-token-pipeline, localization-pipeline, swift-kotlin-bridge-auditor, backend-for-frontend-composer, flutter/rn build runners, mono-repo-orchestrator, swift-format-lint-live.
- `.evolution/` state (state.json, capability-registry.json with 79 entries, coverage-matrix.md, backlog.md, changelog.md, verification-log.md).
- Shared engine extended additively (12 generators/validators + 3 runner tools); validator EXPECTED 49->64; INDEX + dependency map updated.

### Boundary
174 tests pass; both validators READY (64 skills). Flutter/Swift live execution unverified-live (toolchains absent); dry-run plans verified. 0.24 files: 0 missing; changed = shared engine (additive), validator, INDEX, depmap only.

## [0.24.0] — 2026-12-23 — Framework modules, integration & language packs

### Added

- 9 on-demand framework modules under `references/frameworks/` (iOS Swift/SwiftUI, UIKit/Obj-C legacy,
  Android Compose, Android Views legacy, KMP/CMP, Flutter, React Native, MAUI deferred, Capacitor deferred).
- Integration layer under `references/integration/`: decision matrix, interop contracts, shared-code rules,
  consistency sources-of-truth, `compatibility-matrix.json` (9 rows), `dependency-map.json`.
- 6 language packs under `languages/` (Swift, Kotlin, Dart, TypeScript, Objective-C maintenance, C# optional):
  pinned `versions.json`, style/pitfalls/concurrency/memory/null-safety guide, lint configs, bootstrap hints,
  `verify-env.py`, compile probes. No compilers/SDKs bundled.
- `scripts/skills/validate_024_pack.py` + `tests/skills024/`; fixed 3 broken refs in root SKILL.md;
  capability proposal for approval in `references/capability-proposal-0.24.md` (Phase 5 NOT yet implemented).

### Boundary

TypeScript verify PASS + probe prints 42; Kotlin probe compiled+ran (42) with a temporary downloaded
compiler (not bundled). Swift/Dart/Objective-C/C# toolchains absent in sandbox => verify-env FAILs
honestly, live builds unverified. iOS requires macOS+Xcode. All 0.23.0 members preserved except
declared continuity files.

## [0.23.0] — 2026-12-23 — Agent-executable skill library (49 skills)

### Added

- 49 new agent-executable skills under `skills/` (planning A, architecture B, build C, testing D,
  security E, deployment F, monitoring G, cross-platform H), each with template-conformant
  `SKILL.md` (purpose, inputs/outputs, prerequisites, steps, success criteria, failure modes,
  dependencies, example, test/dry-run, integration), an offline-first `scripts/run.py`,
  templates, and pytest coverage in `tests/skills/` (132 tests).
- `scripts/skills/validate_skills_pack.py`, `skills/INDEX.md`,
  `references/skill-dependency-map.json` + `.md` (49 nodes, 173 edges),
  `evals/skills-0.23.0/cases.json` (98 cases), regenerated `CAPABILITY_REGISTRY.md`, audit set.

### Boundary

Offline/dry-run verified. Live Gradle/Xcode builds, device tests, store uploads, and backend
promotion require toolchains/credentials/hardware not present in the build sandbox and are
reported `unverified-live` by the runners — never faked. All 0.22.0 members preserved
byte-for-byte except declared continuity files.

## [0.22.0] — 2026-12-22 — Independent technical verification

### Added

- Independent verifier that recomputes artifact/SBOM bytes, checks ZIP component membership and SHA-256 values, binds the verification record to the SBOM, and verifies RSA/SHA-256 detached signatures with bounded local OpenSSL.
- Signed synthetic fixture, five tamper/missing-file tests, verification guidance, source evidence, and audit continuity.

### Boundary

This verifies local bytes and mathematical signature validity only. It does not establish trust in the supplied public key, GitHub/Sigstore identity, certificate chains, license obligations, vulnerabilities, builds, stores, or production readiness.

## [0.21.0] — 2026-12-22 — Supply-chain evidence policy gate

### Added

- Read-only policy evaluator for artifact-linked CycloneDX/SPDX SBOM declarations, SHA-256 linkage, license allow/deny rules, CycloneDX serial numbers, minimum declared SLSA build levels, and passed attestation evidence.
- Machine-readable policy schema, policy/example bundle, six focused evaluation cases, capability registry, evolution ledger, permission manifest, and source evidence.

### Boundary

The evaluator validates declarations only. It does not parse SBOM component contents, verify signatures, resolve license texts, inspect artifact bytes, execute builds, contact GitHub, or prove vulnerability absence.

## [0.20.0] — 2026-12-22 — Dual-platform release evidence gate

### Added

- Machine-readable shared/Android/iOS release-evidence schema with platform isolation, required categories, artifact identity, and optional provenance links.
- Read-only fail-closed validator producing `READY`, `NEEDS_WORK`, or `BLOCKED` reports.
- CI wiring template, example evidence bundle, focused tests, seven evaluation cases, source evidence, governance, and cumulative ledger.

### Boundary

The gate does not run Gradle, Xcode, device tests, signing, attestation verification, store submission, or production deployment. A digest identifies bytes; an attestation records provenance; neither proves artifact security or store approval.

## [0.19.0] — 2026-12-22 — Hybrid Android+iOS development environment

### Added

Add an operational read-only hybrid project inspector, ordered Android+iOS implementation planner, separate CI evidence template, and dual-platform playbook on top of the 0.18.0 foundation.

### Boundary

No Android/Gradle or Xcode build, signing, store submission, live device test, or production deployment is claimed by static artifacts.

## [0.18.0] — 2026-12-22 — Hybrid Android+iOS development environment

### Added

Add a research-backed hybrid Android+iOS foundation with explicit shared contracts, native adapter seams, parity categories, and separated evidence requirements.

### Boundary

No Android/Gradle or Xcode build, signing, store submission, live device test, or production deployment is claimed by static artifacts.

## [0.17.0] — 2026-12-18 — Global Elite Tool capability graph and planner

### Added

- Read-only Global Elite Tool for exhaustive workspace file/archive-member inventory, hashes, bounded metadata, capability labels, graph edges, capability queries, and deterministic synergy planning.
- Six explicit cross-asset recipes: Android SaaS Studio, Secure Agent Factory, Browser Release Lab, Document Intelligence Pipeline, Skill Factory, and Token-aware Engineering Lab.
- Architecture guide, five-case evaluation contract, claim ledger, preservation report, and focused standard-library tests.

### Boundary

The tool does not execute source, install dependencies, contact networks, access credentials, establish license clearance, or prove Android/runtime production readiness.

## [0.16.0] — 2026-12-18 — Workspace-wide provenance and capability audit

### Added

- Read-only inventory across all 14 uploaded packages with hashes, ZIP CRC, file/skill/manifest/license counts, source decisions, and connector state.
- Reusable standard-library analyzer, acceptance rubric, claim ledger, and additive change manifest.

### Boundary

All 14 packages passed ZIP integrity checks. No uploaded code, dependency install, provider workload, Android build, host installation, or production runtime was performed. Donor material remains subject to license and compatibility review.

## [0.15.0] — 2026-12-13 — PostgreSQL productionization reference for NestJS modular monolith

### Added

- Scoped `references/backend/nestjs-production/` deployment blueprint, Flyway-style PostgreSQL migrations, RLS grants/policies, pool and transaction contract, durable idempotency/job/outbox schema, leased/fenced outbox relay examples, BullMQ-versus-Temporal comparison and single-engine ADR.
- Synthetic tenant fixtures, guarded SQL integration and backup/restore smoke scripts, plus offline job-policy tests and structural validator.
- Source/version/license/access evidence, explicit non-production limits, and additive navigation/continuity updates. Existing NestJS in-memory demo and prior package contents are preserved.

### Verification boundary

- Offline checks, package CRC, and byte-preservation comparison are release gates. PostgreSQL integration and backup/restore were not run: this environment lacks PostgreSQL client/server dependencies and no database was contacted. No production service, NestJS adapter, BullMQ integration, deployment, load/security assessment, or recovery objective was verified. OpenRouter research was bounded (reported cost `$0.0001784`); Gemini API returned HTTP 403; Craft Anything tools were unavailable; MarkItDown check was blocked by missing `magika` and no packages were installed.

## [0.14.0] — 2026-12-13 — Secure SaaS agent workflow playbook

### Added

- Scoped service-side agent workflow playbook for tenant isolation, document revision/chunking, retrieval filtering, citation provenance, prompt-injection isolation, tool allowlists, exact-action approvals, bounded execution/spend/context, retention/deletion, and evaluation gates.
- ADR selecting LangGraph as the single optional resumable workflow runtime; no new framework dependency or duplicated provider adapter was added. Existing SDK examples and `references/agent-intelligence/registry.json` remain unchanged.
- Versioned Android asynchronous run/status/approval/document-deletion OpenAPI contract, synthetic offline fixtures, 12 adversarial evaluation cases, and standard-library/Pytest contract checks.
- Immutable source/license evidence for five candidate repositories, plus a bounded connector/access/cost ledger.

### Verification boundary

- Local offline structural/policy tests and archive preservation/integrity checks are release gates. The Android OpenAPI contract is a documentation contract, not evidence of a deployed backend. Gemini API returned HTTP 403; OpenRouter chat output was incomplete at the configured cap and exact charge was not reported. No live provider workload, Android build, deployment, database/tenant isolation test, or production deletion/budget guarantee was performed.

### Preserved

- Existing agent registry, provider adapters/examples, safety helper, source material, prior package content and examples remain unchanged except for the declared root continuity/navigation metadata.

## [0.13.0] — 2026-12-12 — Optional Android hybrid inference

### Added

- Isolated `references/android-hybrid-inference/` guidance and Kotlin contract templates for optional local inference, preserving cloud inference as baseline and the existing Compose/backend core.
- Deterministic eligibility/router contract; runtime/model capability registry requirements; user consent/privacy behavior; model download, integrity, cache and eviction lifecycle; offline rules and bounded cloud fallback.
- Runtime maturity/license comparison based on current official LiteRT-LM, LiteRT, AI Edge Gallery and ONNX Runtime references; no dependency added.
- Benchmark protocol for latency, memory, battery, quality and APK/AAB footprint; rollout/kill flags; fake runtime/router test template and evaluation cases.

### Verification boundary

- The cited official web documentation and upstream repository metadata were selectively reviewed and summarized in the dated evidence note. The package templates were statically inspected and archive/preservation checks run. No Android Gradle build, native runtime execution, physical-device benchmark, dependency resolution, model download or license/legal review was performed. Production adoption remains conditional on those gates.

### Preserved

- All 0.12.0 and earlier package material is retained; only declared continuity metadata is updated. No model weights, credentials, runtime binary or provider SDK was added.

## [0.12.0] — 2026-12-12 — Production AI gateway blueprint

### Added

- Optional `references/ai-gateway/` provider-neutral contract, production security/resilience/budgeting blueprint, policy example, append-only usage event schema, and ADR preserving the existing single gateway boundary.
- Offline pure policy helpers and contract tests for provider allowlists, response/stream/usage contracts, bounded retry/fallback, and worst-case attempt spend reservation.
- Scoped provenance for LiteLLM, Portkey and Helicone references; existing six agent adapters, LiteLLM pin and examples remain unchanged.

### Verification boundary

- Static/offline tests and additive ZIP preservation are recorded in the 0.12.0 audit artifacts. This release does not add or deploy a gateway, call a live model, configure provider secrets, prove a hard production billing cap, or establish universal upstream cancellation.

### Preserved

- Existing six adapters (LangGraph, Agno, LlamaIndex, LiteLLM, Langfuse and OpenAI Agents SDK), their registry, examples and all prior package content remain unchanged except for declared continuity metadata.



## [0.10.0] — 2026-12-12 — Production architecture playbook

### Added

- Provider-neutral product architecture references for a Global AI SaaS Android application: C4 context/container/component views, deployment topology, trust boundaries, AI request dynamic flow, domain ownership and one system of record per requested domain.
- Explicit identity, billing/entitlement and AI-execution ownership boundaries, with links back to the existing backend and agent-intelligence guidance instead of duplicating their implementation advice.
- Representative OpenAPI 3.1 and AsyncAPI 3.1 contracts, a canonical JSON Schema event envelope, idempotency/error/versioning rules, dependency guardrails, failure-mode matrix and ADR template.
- Machine-readable architecture evaluation cases, 0.10.0 claim ledger/acceptance rubric/change manifest, and an offline validator.

### Research anchors

- C4 Model and Structurizr models-as-code documentation; OpenAPI latest specification; AsyncAPI 3.1.0; architecture-decision-record guidance. URLs and synthesis boundaries are recorded in `references/architecture-playbook/README.md`.

### Verified boundary

- Offline JSON parsing, architecture reference validation, ZIP integrity, additive preservation comparison and link-target checks are required release gates. No Android SDK build, provider call, billing webhook, live broker, deployment, load/security scan or production SLO evidence was run. The production-readiness score remains not calculated.

### Preserved

- All prior package content, source archives, UI/UX/backend/agent-intelligence guidance and prior continuity records remain retained; the new layer is additive.
## [0.11.0] — 2026-12-12 — Native Android SaaS client extension

### Added

- Additive `references/android-saas/` playbook for scalable Kotlin/Compose multi-feature SaaS clients: feature contracts, repository boundaries, Hilt session security, Room/DataStore offline-first state, WorkManager sync, explicit conflict policies, typed Navigation 3/deep links, and phone/tablet/foldable layouts.
- Compiling-sized feature contract, repository, ViewModel, unit-test, and Compose UI-test templates.
- Compatibility matrix reconciled with the existing Threadline version catalog, plus exact source/version/license evidence for Android Compose, Now in Android, Architecture Samples, Compose Samples, and Hilt guidance.

### Preserved

- Threadline modules and reference implementation, all prior source archives, manifests, audit records, and prior guidance remain unchanged except for additive documentation/metadata pointers.

### Verification boundary

- Source inspection and offline package assembly are recorded; no Android SDK/Gradle build was run for the new templates in this sandbox.

