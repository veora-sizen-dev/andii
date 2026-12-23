# Capability Registry — Android App Builder 0.24.0v

Existing capabilities (E1–E14, unchanged from 0.22.0) plus the 0.23.0 agent-executable library.

| ID | Capability | Trigger | Implementation | Status |
|---|---|---|---|---|
| E1–E14 | UI/UX, android-saas, backend, nestjs-production, agent-intelligence, ai-gateway, hybrid inference, hybrid foundation, evidence gates (×3), workspace audit/Global Elite, replica bridge, source routing | see domain packs in SKILL.md | `references/…`, `scripts/…` | verified offline (0.22) |
| A-01 | Turn a raw product brief into a PRD with user stories, acceptance criteria, and explicit non-goals. | product-brief-to-prd | `skills/planning/product-brief-to-prd/` | verified offline (tests/skills) |
| A-02 | Recommend native/KMP/hybrid-web/shared-UI per feature with a scored, recorded ADR. | platform-strategy-decider | `skills/planning/platform-strategy-decider/` | verified offline (tests/skills) |
| A-03 | Emit a phased roadmap with milestone acceptance tests from a PRD and platform strategy. | roadmap-milestone-planner | `skills/planning/roadmap-milestone-planner/` | verified offline (tests/skills) |
| A-04 | Link every acceptance criterion to design elements, test cases, and evidence records. | requirements-traceability | `skills/planning/requirements-traceability/` | verified offline (tests/skills) |
| A-05 | Generate a STRIDE threat model and risk register tailored to the planned product. | risk-threat-modeler | `skills/planning/risk-threat-modeler/` | verified offline (tests/skills) |
| A-06 | Estimate effort bands per story and cut a shippable MVP scope with explicit deferrals. | estimation-scope-cutter | `skills/planning/estimation-scope-cutter/` | verified offline (tests/skills) |
| B-01 | Design versioned OpenAPI/GraphQL contracts with a standard error envelope, linted before code. | api-contract-first-designer | `skills/architecture/api-contract-first-designer/` | verified offline (tests/skills) |
| B-02 | Scaffold a Kotlin Multiplatform shared module with commonMain/androidMain/iosMain expect/actual seams. | kmp-shared-module-scaffolder | `skills/architecture/kmp-shared-module-scaffolder/` | verified offline (tests/skills) |
| B-03 | Scaffold SwiftUI feature modules as Swift Package Manager packages with previews and tests. | ios-swiftui-module-scaffolder | `skills/architecture/ios-swiftui-module-scaffolder/` | verified offline (tests/skills) |
| B-04 | Scaffold Compose feature modules aligned to the android-saas templates through one governed entry point. | android-feature-module-scaffolder | `skills/architecture/android-feature-module-scaffolder/` | verified offline (tests/skills) |
| B-05 | Verify dependency direction and architecture rules across Gradle, SPM, and KMP module graphs. | module-boundary-enforcer | `skills/architecture/module-boundary-enforcer/` | verified offline (tests/skills) |
| B-06 | Design Room/Core Data/Postgres schemas plus one sync/conflict policy as a single contract set. | data-model-sync-designer | `skills/architecture/data-model-sync-designer/` | verified offline (tests/skills) |
| B-07 | Specify OIDC/passkey/biometric session flows identically for Android, iOS, and backend. | auth-session-bridge | `skills/architecture/auth-session-bridge/` | verified offline (tests/skills) |
| C-01 | Run Gradle builds/tests with structured logs, variant matrix, and failure triage. | gradle-build-runner | `skills/build/gradle-build-runner/` | verified offline (tests/skills) |
| C-02 | Run Xcode/SPM builds and tests with the same structured reporting as the Gradle runner. | xcode-build-runner | `skills/build/xcode-build-runner/` | verified offline (tests/skills) |
| C-03 | Regenerate Room schemas, API clients (Kotlin/Swift), and protobuf stubs from contracts. | codegen-pipeline | `skills/build/codegen-pipeline/` | verified offline (tests/skills) |
| C-04 | Assemble signed-ready AAB/IPA bundles with SBOM, checksums, and a provenance manifest. | artifact-packager | `skills/build/artifact-packager/` | verified offline (tests/skills) |
| C-05 | Scan Gradle/SPM/npm dependency graphs against advisories and emit a gated report. | dependency-vulnerability-scanner | `skills/build/dependency-vulnerability-scanner/` | verified offline (tests/skills) |
| C-06 | Plan and apply SDK/dependency upgrades (compileSdk, AGP, Xcode, Swift) with rollback points. | sdk-upgrade-migrator | `skills/build/sdk-upgrade-migrator/` | verified offline (tests/skills) |
| D-01 | Run JVM and instrumented Android tests and publish JUnit/coverage summaries. | android-test-runner | `skills/testing/android-test-runner/` | verified offline (tests/skills) |
| D-02 | Run XCTest/XCUITest and Swift Testing suites and publish result summaries. | ios-test-runner | `skills/testing/ios-test-runner/` | verified offline (tests/skills) |
| D-03 | Execute OpenAPI/pact-style contract tests between mobile clients and the SaaS backend. | contract-test-runner | `skills/testing/contract-test-runner/` | verified offline (tests/skills) |
| D-04 | Author and run identical JSON test vectors on Android, iOS, and backend. | shared-test-vectors | `skills/testing/shared-test-vectors/` | verified offline (tests/skills) |
| D-05 | Capture and compare UI screenshots (Compose/SwiftUI previews, Maestro flows) with thresholds. | snapshot-visual-regression | `skills/testing/snapshot-visual-regression/` | verified offline (tests/skills) |
| D-06 | Run detekt/ktlint/SwiftLint/SwiftFormat with auto-fix reporting, gated for CI. | lint-format-gate | `skills/testing/lint-format-gate/` | verified offline (tests/skills) |
| D-07 | Run Macrobenchmark/XCMeasure baselines and startup budgets, diffed against thresholds. | performance-benchmark-runner | `skills/testing/performance-benchmark-runner/` | verified offline (tests/skills) |
| D-08 | Enforce line/branch coverage and duplication thresholds per module. | coverage-quality-gate | `skills/testing/coverage-quality-gate/` | verified offline (tests/skills) |
| E-01 | Run MASVS-aligned mobile hardening checks: pinning, secure storage, flags, WebView, deep links. | mobile-hardening-checker | `skills/security/mobile-hardening-checker/` | verified offline (tests/skills) |
| E-02 | Scan repositories and artifacts for leaked keys/tokens with redacted reporting. | secrets-scanner | `skills/security/secrets-scanner/` | verified offline (tests/skills) |
| E-03 | Emit iOS Privacy Manifest and Android Data-Safety answers from a data-collection inventory. | privacy-manifest-generator | `skills/security/privacy-manifest-generator/` | verified offline (tests/skills) |
| E-04 | Run SAST and backend/mobile DAST suites and normalise findings into one gated report. | sast-dast-orchestrator | `skills/security/sast-dast-orchestrator/` | verified offline (tests/skills) |
| E-05 | Implement passkey and biometric unlock flows (Android Credential Manager, iOS ASAuthorization). | passkey-biometric-flows | `skills/security/passkey-biometric-flows/` | verified offline (tests/skills) |
| E-06 | Specify unified secure storage: Keystore/Keychain keys protecting encrypted local stores. | secure-storage-bridge | `skills/security/secure-storage-bridge/` | verified offline (tests/skills) |
| E-07 | Resolve licences for every dependency and gate distribution with obligations report. | dependency-license-clearance | `skills/security/dependency-license-clearance/` | verified offline (tests/skills) |
| F-01 | Provide fastlane lanes for Play Console and App Store Connect: build, metadata, phased rollout. | store-release-lanes | `skills/deployment/store-release-lanes/` | verified offline (tests/skills) |
| F-02 | Document signing-key generation, custody, rotation, and recovery without ever storing secrets. | signing-key-manager | `skills/deployment/signing-key-manager/` | verified offline (tests/skills) |
| F-03 | Emit GitHub Actions workflows wiring build, test, lint, evidence gates, and manual release. | ci-pipeline-builder | `skills/deployment/ci-pipeline-builder/` | verified offline (tests/skills) |
| F-04 | Promote backend builds dev to staging to prod with migrations, health checks, and rollback. | backend-deploy-promoter | `skills/deployment/backend-deploy-promoter/` | verified offline (tests/skills) |
| F-05 | Generate store release notes and a changelog from commits/PRs per release train. | release-notes-changelog | `skills/deployment/release-notes-changelog/` | verified offline (tests/skills) |
| F-06 | Manage phased rollouts, kill switches, and rollback triggers tied to monitoring signals. | rollout-experiment-manager | `skills/deployment/rollout-experiment-manager/` | verified offline (tests/skills) |
| G-01 | Wire crash reporting and analytics SDKs behind one facade for Android and iOS. | crash-analytics-instrumentation | `skills/monitoring/crash-analytics-instrumentation/` | verified offline (tests/skills) |
| G-02 | Provide remote-config/feature-flag client patterns (flags, kill switches, targeted rollout). | feature-flag-client | `skills/monitoring/feature-flag-client/` | verified offline (tests/skills) |
| G-03 | Coordinate FCM (Android) and APNs (iOS) push with backend fan-out and deep-link routing. | push-notification-coordinator | `skills/monitoring/push-notification-coordinator/` | verified offline (tests/skills) |
| G-04 | Wire OpenTelemetry traces/metrics and SLO alerts from mobile through backend. | observability-slo-alerts | `skills/monitoring/observability-slo-alerts/` | verified offline (tests/skills) |
| G-05 | Run the A/B test lifecycle: hypothesis, assignment, metrics, and decision record. | ab-test-experimentation | `skills/monitoring/ab-test-experimentation/` | verified offline (tests/skills) |
| H-01 | Diff feature and behaviour parity across Android, iOS, backend, and hybrid-web; emit gap report. | platform-parity-checker | `skills/cross-platform/platform-parity-checker/` | verified offline (tests/skills) |
| H-02 | Design and validate app links and Universal Links pairs with routing and fallbacks. | deep-link-universal-link | `skills/cross-platform/deep-link-universal-link/` | verified offline (tests/skills) |
| H-03 | Coordinate Capacitor-style hybrid web shells (assets, bridge APIs, store compliance) as counterparts. | hybrid-web-shell-coordinator | `skills/cross-platform/hybrid-web-shell-coordinator/` | verified offline (tests/skills) |
| H-04 | Specify end-to-end offline sync: queues, retries, conflict resolution, and server reconciliation. | offline-sync-conflict-coordinator | `skills/cross-platform/offline-sync-conflict-coordinator/` | verified offline (tests/skills) |

New skills are offline-first: generators/validators/analyzers run anywhere; build/test
runners need the live toolchain (JDK/Gradle, macOS/Xcode, device) and otherwise report
`unverified-live`. No skill embeds credentials or contacts stores/networks by default.

| FW-ALL | Framework modules (9 stacks) + integration docs + compatibility/dependency maps | stack selection / cross-stack work | `references/frameworks/`, `references/integration/` | verified offline (validate_024_pack) |
| LANG-ALL | Language packs (6): pinned manifests, style, lint configs, verify-env, probes | toolchain/language questions | `languages/` | TS PASS + Kotlin probe compiled here; Swift/Dart/Obj-C/C# unverified-live (no toolchains) |

| X-ALL | Four-axis expansion X-01..15 + references/{android,ios,hybrid,saas,shared} + SOURCES.md/STATE.md | Android/iOS/Hybrid/SaaS/Shared depth | `skills/`, `references/{android,ios,hybrid,saas,shared}/` | verified offline (258 tests); iOS live Not tested |
