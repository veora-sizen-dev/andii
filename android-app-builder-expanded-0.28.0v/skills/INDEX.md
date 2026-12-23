# Skill Index — android-app-builder-expanded 0.23.0v (49 skills)

Additive sub-package. The root `SKILL.md` routes here; each folder is self-contained
(SKILL.md + scripts/run.py + templates/ + test). Existing E1–E14 capabilities are unchanged.

## Planning & product definition

- **A-01** `product-brief-to-prd` — Turn a raw product brief into a PRD with user stories, acceptance criteria, and explicit non-goals. → `skills/planning/product-brief-to-prd/SKILL.md`
- **A-02** `platform-strategy-decider` — Recommend native/KMP/hybrid-web/shared-UI per feature with a scored, recorded ADR. → `skills/planning/platform-strategy-decider/SKILL.md`
- **A-03** `roadmap-milestone-planner` — Emit a phased roadmap with milestone acceptance tests from a PRD and platform strategy. → `skills/planning/roadmap-milestone-planner/SKILL.md`
- **A-04** `requirements-traceability` — Link every acceptance criterion to design elements, test cases, and evidence records. → `skills/planning/requirements-traceability/SKILL.md`
- **A-05** `risk-threat-modeler` — Generate a STRIDE threat model and risk register tailored to the planned product. → `skills/planning/risk-threat-modeler/SKILL.md`
- **A-06** `estimation-scope-cutter` — Estimate effort bands per story and cut a shippable MVP scope with explicit deferrals. → `skills/planning/estimation-scope-cutter/SKILL.md`
## Architecture & contracts

- **B-01** `api-contract-first-designer` — Design versioned OpenAPI/GraphQL contracts with a standard error envelope, linted before code. → `skills/architecture/api-contract-first-designer/SKILL.md`
- **B-02** `kmp-shared-module-scaffolder` — Scaffold a Kotlin Multiplatform shared module with commonMain/androidMain/iosMain expect/actual seams. → `skills/architecture/kmp-shared-module-scaffolder/SKILL.md`
- **B-03** `ios-swiftui-module-scaffolder` — Scaffold SwiftUI feature modules as Swift Package Manager packages with previews and tests. → `skills/architecture/ios-swiftui-module-scaffolder/SKILL.md`
- **B-04** `android-feature-module-scaffolder` — Scaffold Compose feature modules aligned to the android-saas templates through one governed entry point. → `skills/architecture/android-feature-module-scaffolder/SKILL.md`
- **B-05** `module-boundary-enforcer` — Verify dependency direction and architecture rules across Gradle, SPM, and KMP module graphs. → `skills/architecture/module-boundary-enforcer/SKILL.md`
- **B-06** `data-model-sync-designer` — Design Room/Core Data/Postgres schemas plus one sync/conflict policy as a single contract set. → `skills/architecture/data-model-sync-designer/SKILL.md`
- **B-07** `auth-session-bridge` — Specify OIDC/passkey/biometric session flows identically for Android, iOS, and backend. → `skills/architecture/auth-session-bridge/SKILL.md`
## Build & code generation

- **C-01** `gradle-build-runner` — Run Gradle builds/tests with structured logs, variant matrix, and failure triage. → `skills/build/gradle-build-runner/SKILL.md`
- **C-02** `xcode-build-runner` — Run Xcode/SPM builds and tests with the same structured reporting as the Gradle runner. → `skills/build/xcode-build-runner/SKILL.md`
- **C-03** `codegen-pipeline` — Regenerate Room schemas, API clients (Kotlin/Swift), and protobuf stubs from contracts. → `skills/build/codegen-pipeline/SKILL.md`
- **C-04** `artifact-packager` — Assemble signed-ready AAB/IPA bundles with SBOM, checksums, and a provenance manifest. → `skills/build/artifact-packager/SKILL.md`
- **C-05** `dependency-vulnerability-scanner` — Scan Gradle/SPM/npm dependency graphs against advisories and emit a gated report. → `skills/build/dependency-vulnerability-scanner/SKILL.md`
- **C-06** `sdk-upgrade-migrator` — Plan and apply SDK/dependency upgrades (compileSdk, AGP, Xcode, Swift) with rollback points. → `skills/build/sdk-upgrade-migrator/SKILL.md`
## Testing & quality

- **D-01** `android-test-runner` — Run JVM and instrumented Android tests and publish JUnit/coverage summaries. → `skills/testing/android-test-runner/SKILL.md`
- **D-02** `ios-test-runner` — Run XCTest/XCUITest and Swift Testing suites and publish result summaries. → `skills/testing/ios-test-runner/SKILL.md`
- **D-03** `contract-test-runner` — Execute OpenAPI/pact-style contract tests between mobile clients and the SaaS backend. → `skills/testing/contract-test-runner/SKILL.md`
- **D-04** `shared-test-vectors` — Author and run identical JSON test vectors on Android, iOS, and backend. → `skills/testing/shared-test-vectors/SKILL.md`
- **D-05** `snapshot-visual-regression` — Capture and compare UI screenshots (Compose/SwiftUI previews, Maestro flows) with thresholds. → `skills/testing/snapshot-visual-regression/SKILL.md`
- **D-06** `lint-format-gate` — Run detekt/ktlint/SwiftLint/SwiftFormat with auto-fix reporting, gated for CI. → `skills/testing/lint-format-gate/SKILL.md`
- **D-07** `performance-benchmark-runner` — Run Macrobenchmark/XCMeasure baselines and startup budgets, diffed against thresholds. → `skills/testing/performance-benchmark-runner/SKILL.md`
- **D-08** `coverage-quality-gate` — Enforce line/branch coverage and duplication thresholds per module. → `skills/testing/coverage-quality-gate/SKILL.md`
## Security & privacy

- **E-01** `mobile-hardening-checker` — Run MASVS-aligned mobile hardening checks: pinning, secure storage, flags, WebView, deep links. → `skills/security/mobile-hardening-checker/SKILL.md`
- **E-02** `secrets-scanner` — Scan repositories and artifacts for leaked keys/tokens with redacted reporting. → `skills/security/secrets-scanner/SKILL.md`
- **E-03** `privacy-manifest-generator` — Emit iOS Privacy Manifest and Android Data-Safety answers from a data-collection inventory. → `skills/security/privacy-manifest-generator/SKILL.md`
- **E-04** `sast-dast-orchestrator` — Run SAST and backend/mobile DAST suites and normalise findings into one gated report. → `skills/security/sast-dast-orchestrator/SKILL.md`
- **E-05** `passkey-biometric-flows` — Implement passkey and biometric unlock flows (Android Credential Manager, iOS ASAuthorization). → `skills/security/passkey-biometric-flows/SKILL.md`
- **E-06** `secure-storage-bridge` — Specify unified secure storage: Keystore/Keychain keys protecting encrypted local stores. → `skills/security/secure-storage-bridge/SKILL.md`
- **E-07** `dependency-license-clearance` — Resolve licences for every dependency and gate distribution with obligations report. → `skills/security/dependency-license-clearance/SKILL.md`
## Deployment & release

- **F-01** `store-release-lanes` — Provide fastlane lanes for Play Console and App Store Connect: build, metadata, phased rollout. → `skills/deployment/store-release-lanes/SKILL.md`
- **F-02** `signing-key-manager` — Document signing-key generation, custody, rotation, and recovery without ever storing secrets. → `skills/deployment/signing-key-manager/SKILL.md`
- **F-03** `ci-pipeline-builder` — Emit GitHub Actions workflows wiring build, test, lint, evidence gates, and manual release. → `skills/deployment/ci-pipeline-builder/SKILL.md`
- **F-04** `backend-deploy-promoter` — Promote backend builds dev to staging to prod with migrations, health checks, and rollback. → `skills/deployment/backend-deploy-promoter/SKILL.md`
- **F-05** `release-notes-changelog` — Generate store release notes and a changelog from commits/PRs per release train. → `skills/deployment/release-notes-changelog/SKILL.md`
- **F-06** `rollout-experiment-manager` — Manage phased rollouts, kill switches, and rollback triggers tied to monitoring signals. → `skills/deployment/rollout-experiment-manager/SKILL.md`
## Monitoring, analytics & engagement

- **G-01** `crash-analytics-instrumentation` — Wire crash reporting and analytics SDKs behind one facade for Android and iOS. → `skills/monitoring/crash-analytics-instrumentation/SKILL.md`
- **G-02** `feature-flag-client` — Provide remote-config/feature-flag client patterns (flags, kill switches, targeted rollout). → `skills/monitoring/feature-flag-client/SKILL.md`
- **G-03** `push-notification-coordinator` — Coordinate FCM (Android) and APNs (iOS) push with backend fan-out and deep-link routing. → `skills/monitoring/push-notification-coordinator/SKILL.md`
- **G-04** `observability-slo-alerts` — Wire OpenTelemetry traces/metrics and SLO alerts from mobile through backend. → `skills/monitoring/observability-slo-alerts/SKILL.md`
- **G-05** `ab-test-experimentation` — Run the A/B test lifecycle: hypothesis, assignment, metrics, and decision record. → `skills/monitoring/ab-test-experimentation/SKILL.md`
## Cross-platform & hybrid coordination

- **H-01** `platform-parity-checker` — Diff feature and behaviour parity across Android, iOS, backend, and hybrid-web; emit gap report. → `skills/cross-platform/platform-parity-checker/SKILL.md`
- **H-02** `deep-link-universal-link` — Design and validate app links and Universal Links pairs with routing and fallbacks. → `skills/cross-platform/deep-link-universal-link/SKILL.md`
- **H-03** `hybrid-web-shell-coordinator` — Coordinate Capacitor-style hybrid web shells (assets, bridge APIs, store compliance) as counterparts. → `skills/cross-platform/hybrid-web-shell-coordinator/SKILL.md`
- **H-04** `offline-sync-conflict-coordinator` — Specify end-to-end offline sync: queues, retries, conflict resolution, and server reconciliation. → `skills/cross-platform/offline-sync-conflict-coordinator/SKILL.md`

Dependency graph: `references/skill-dependency-map.json` (+ `.md`).
Validation: `python3 scripts/skills/validate_skills_pack.py` (added in 0.23.0).

## Cycle 1 additions (0.25.0v, P-24-01..15)

- **P-24-01** `flutter-project-scaffolder` — Scaffold Flutter apps with platform-channel seams and golden tests. → `skills/architecture/flutter-project-scaffolder/SKILL.md`
- **P-24-02** `rn-project-scaffolder` — Scaffold React Native (New Arch/TS) apps with TurboModule specs. → `skills/architecture/rn-project-scaffolder/SKILL.md`
- **P-24-03** `framework-picker-wizard` — Score whole frameworks over the compatibility matrix and emit an ADR. → `skills/planning/framework-picker-wizard/SKILL.md`
- **P-24-04** `migration-path-planner` — Plan UI-stack migrations as dependency-ordered slices with exit tests. → `skills/planning/migration-path-planner/SKILL.md`
- **P-24-05** `store-compliance-checker` — Audit a full store submission bundle against per-store requirements. → `skills/deployment/store-compliance-checker/SKILL.md`
- **P-24-06** `platform-channel-designer` — Design versioned Flutter channels / RN TurboModules with payload schemas. → `skills/cross-platform/platform-channel-designer/SKILL.md`
- **P-24-07** `kmp-export-surface-freezer` — Freeze and version the Kotlin/Native export surface for native consumers. → `skills/cross-platform/kmp-export-surface-freezer/SKILL.md`
- **P-24-08** `design-token-pipeline` — Export one token source to all stacks and report drift. → `skills/cross-platform/design-token-pipeline/SKILL.md`
- **P-24-09** `localization-pipeline` — Generate Android/iOS/ARB/RN catalogues from one source; flag gaps. → `skills/cross-platform/localization-pipeline/SKILL.md`
- **P-24-10** `swift-kotlin-bridge-auditor` — Audit bridging/K-N seams for unversioned exports and native retention. → `skills/cross-platform/swift-kotlin-bridge-auditor/SKILL.md`
- **P-24-11** `backend-for-frontend-composer` — Compose per-client BFF aggregation contracts over existing APIs. → `skills/architecture/backend-for-frontend-composer/SKILL.md`
- **P-24-12** `flutter-build-runner` — Run flutter analyze/test/build with structured, gated reports. → `skills/build/flutter-build-runner/SKILL.md`
- **P-24-13** `rn-build-runner` — Run RN jest/typecheck/native tasks with structured reports. → `skills/build/rn-build-runner/SKILL.md`
- **P-24-14** `mono-repo-orchestrator` — Validate and wave-order a polyglot mono-repo build DAG. → `skills/build/mono-repo-orchestrator/SKILL.md`
- **P-24-15** `swift-format-lint-live` — Run SwiftLint/SwiftFormat live behind the D-06 gate. → `skills/testing/swift-format-lint-live/SKILL.md`

## Cycle 2 additions (0.26.0v, P-24-16..30)

- **P-24-16** `dart-analyze-gate` — Run dart analyze/format live behind the D-06/D-08 gates. → `skills/testing/dart-analyze-gate/SKILL.md`
- **P-24-17** `flutter-test-runner` — Run flutter test + integration_test with structured summaries. → `skills/testing/flutter-test-runner/SKILL.md`
- **P-24-18** `rn-test-runner` — Run RN Jest/RNTL + Detox/Maestro E2E with summaries. → `skills/testing/rn-test-runner/SKILL.md`
- **P-24-19** `golden-snapshot-multi` — Govern Flutter goldens + RN snapshots under D-05 thresholds. → `skills/testing/golden-snapshot-multi/SKILL.md`
- **P-24-20** `a11y-audit-multi` — Cross-stack accessibility audits (VoiceOver/RN/Flutter semantics). → `skills/testing/a11y-audit-multi/SKILL.md`
- **P-24-21** `device-matrix-planner` — Plan device/OS matrix with evidence slots per store tier. → `skills/testing/device-matrix-planner/SKILL.md`
- **P-24-22** `pinning-multiplatform` — Emit per-stack certificate pinning configs + rotation runbook. → `skills/security/pinning-multiplatform/SKILL.md`
- **P-24-23** `secure-storage-adapters` — Concrete Keychain/Keystore/MMkv/Drift-secure adapters per E-06. → `skills/security/secure-storage-adapters/SKILL.md`
- **P-24-24** `webview-hardening-kit` — Hardened WebView/Capacitor profiles with CSP + allowlists. → `skills/security/webview-hardening-kit/SKILL.md`
- **P-24-25** `plugin-supply-chain-auditor` — Audit pub/RN-native/MAUI plugin pins, licenses, CVEs. → `skills/security/plugin-supply-chain-auditor/SKILL.md`
- **P-24-26** `entitlement-billing-verifier` — Verify Play Billing/StoreKit/RN-IAP entitlements server-side. → `skills/security/entitlement-billing-verifier/SKILL.md`
- **P-24-27** `flutter-release-lanes` — fastlane lanes for Flutter AAB/IPA + submission gates. → `skills/deployment/flutter-release-lanes/SKILL.md`
- **P-24-28** `eas-release-lanes` — EAS Build/Submit lanes with OTA policy gate. → `skills/deployment/eas-release-lanes/SKILL.md`
- **P-24-29** `mawi-capacitor-lanes` — Deferred-tier (MAUI/Capacitor) release lanes with macOS gates. → `skills/deployment/mawi-capacitor-lanes/SKILL.md`
- **P-24-30** `ota-update-governance` — Govern RN OTA / shell updates: staged rollout, rollback, kill switch. → `skills/deployment/ota-update-governance/SKILL.md`

## Four-axis expansion (0.27.0v, X-01..15)

- **X-01** `android-hilt-di-wiring` — Wire Hilt DI (modules/scopes/injections/tests) for Compose apps. → `skills/architecture/android-hilt-di-wiring/SKILL.md`
- **X-02** `android-data-layer-designer` — Design Room/DataStore/WorkManager data layer with repositories. → `skills/architecture/android-data-layer-designer/SKILL.md`
- **X-03** `android-release-performance` — Release readiness: R8, Baseline Profiles, AAB + startup budgets. → `skills/build/android-release-performance/SKILL.md`
- **X-04** `android-version-compat-matrix` — Check project versions vs verified Kotlin/Compose/AGP floors. → `skills/build/android-version-compat-matrix/SKILL.md`
- **X-05** `ios-swift-concurrency-auditor` — Audit Swift Concurrency isolation/Sendable/Task risks. → `skills/testing/ios-swift-concurrency-auditor/SKILL.md`
- **X-06** `ios-privacy-storage-release` — Validate PrivacyInfo, Keychain classes, TestFlight readiness. → `skills/deployment/ios-privacy-storage-release/SKILL.md`
- **X-07** `ios-storekit-entitlement-designer` — Design StoreKit 2 products/entitlements + server verification. → `skills/security/ios-storekit-entitlement-designer/SKILL.md`
- **X-08** `hybrid-framework-decision-recorder` — Record KMP/Flutter/RN decision ADR with owned bridges. → `skills/planning/hybrid-framework-decision-recorder/SKILL.md`
- **X-09** `kmp-shared-core-designer` — Design KMP shared core (domain/data/DI/expect-actual). → `skills/cross-platform/kmp-shared-core-designer/SKILL.md`
- **X-10** `saas-multitenancy-rbac-designer` — Design tenant isolation + RBAC claims for global SaaS. → `skills/architecture/saas-multitenancy-rbac-designer/SKILL.md`
- **X-11** `saas-billing-stripe-designer` — Design Stripe billing domain + entitlement projection. → `skills/architecture/saas-billing-stripe-designer/SKILL.md`
- **X-12** `saas-api-versioning-i18n` — API versioning/deprecation + i18n/RTL error catalogs. → `skills/architecture/saas-api-versioning-i18n/SKILL.md`
- **X-13** `saas-privacy-gdpr-180707` — GDPR + Algeria Law 18-07 engineering readiness check. → `skills/security/saas-privacy-gdpr-180707/SKILL.md`
- **X-14** `saas-backup-observability` — Backup/PITR/restore drills + SLO observability design. → `skills/deployment/saas-backup-observability/SKILL.md`
- **X-15** `shared-cicd-security-release` — Unified CI/CD security gates + staged rollout governance. → `skills/deployment/shared-cicd-security-release/SKILL.md`

## Deferred-tier scaffolders (0.28.0v, Y-01..02)

- **Y-01** `dotnet-maui-scaffolder` — Generate .NET MAUI scaffold plan (MVVM, targets, .NET 10 LTS floor). → `skills/build/dotnet-maui-scaffolder/SKILL.md`
- **Y-02** `capacitor-scaffolder` — Generate Capacitor scaffold plan (platforms, H-03 bridge check, 8.7.2 floor). → `skills/build/capacitor-scaffolder/SKILL.md`
