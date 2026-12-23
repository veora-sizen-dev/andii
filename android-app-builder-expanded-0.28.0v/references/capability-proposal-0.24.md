# Phase 4 Capability Proposal — 0.24.0 → proposed 0.25.0 (STOPPED for approval)

30 new agent-usable capabilities grouped by lifecycle. Each: one-line purpose, target stacks,
dependencies, difference from existing (0.23 skills A–H / E1–E14 / 0.24 frameworks+languages).
**None implemented yet.** Approve / trim / reject before Phase 5. Overlap rule: every item is
≤~20% overlapping an existing capability, with the delta stated; B-04-style consolidation was
already done in 0.23 and is not repeated here.

## Planning (5)

| ID | Capability | Purpose | Stacks | Depends on | Differs from existing |
|---|---|---|---|---|---|
| P-24-01 | `flutter-project-scaffolder` | Scaffold Flutter app with channel seams + golden tests | Flutter | languages/dart, A-02 | B-03/B-04 scaffold Swift/Kotlin only; Flutter had no scaffolder |
| P-24-02 | `rn-project-scaffolder` | Scaffold RN (New Arch/Expo) with TurboModule specs | React Native | languages/typescript, A-02 | H-03 coordinates shells; no RN authoring scaffold existed |
| P-24-03 | `framework-picker-wizard` | Interactive A-02 scoring over the 9-row compatibility matrix → ADR | All | integration/decision-matrix | A-02 scores features; this scores whole frameworks incl. deferred tiers |
| P-24-04 | `migration-path-planner` | Plan Views→Compose / UIKit→SwiftUI / RN old→new-arch migrations in slices | Android legacy, iOS legacy, RN | frameworks legacy modules | C-06 upgrades versions; this migrates UI stacks incrementally |
| P-24-05 | `store-compliance-checker` | Pre-submission checklist runner (privacy, permissions, billing, families) | All stores | E-03, F-01 | E-03 generates declarations; this audits the whole submission bundle |

## Architecture (6)

| ID | Capability | Purpose | Stacks | Depends on | Differs from existing |
|---|---|---|---|---|---|
| P-24-06 | `platform-channel-designer` | Design versioned Flutter channels / RN TurboModules with payload schemas | Flutter, RN | interop-contracts, B-01 | Interop doc describes; no designer/generator existed |
| P-24-07 | `kmp-export-surface-freezer` | Freeze/version Kotlin/Native exports consumed by SwiftUI | KMP, iOS | B-02, B-05 | B-02 scaffolds; this governs the exported API lifecycle |
| P-24-08 | `design-token-pipeline` | Export E1 tokens to Flutter/RN/MAUI/Capacitor formats + drift check | All UI | E1 generate_theme, D-05 | E1 generates Android tokens; cross-stack export/drift is new |
| P-24-09 | `localization-pipeline` | Generate/check Android+iOS+ARB+RN+resx catalogues from one source | All | consistency.md, E1 RTL | E1 covers Android RTL; multi-format catalogue generation is new |
| P-24-10 | `swift-kotlin-bridge-auditor` | Audit bridging headers/Obj-C seams and K/N exports for leaks | iOS legacy, KMP | ios-uikit-objc module | No interop auditor existed (E-01 is hardening, not bridging) |
| P-24-11 | `backend-for-frontend-composer` | Compose BFF aggregation contracts per client family | Backend + all clients | B-01, E3 blueprints | E3 designs APIs; per-client BFF composition is new |

## Build (5)

| ID | Capability | Purpose | Stacks | Depends on | Differs from existing |
|---|---|---|---|---|---|
| P-24-12 | `flutter-build-runner` | Run flutter build/test with structured reports (dry-run honest) | Flutter | C-01/C-02 pattern, languages/dart | C-01/C-02 cover Gradle/Xcode only |
| P-24-13 | `rn-build-runner` | Run Metro/Jest + native builds (EAS/Gradle/Xcode) structured | RN | C-01/C-02, languages/typescript | No RN runner existed |
| P-24-14 | `mono-repo-orchestrator` | Build/test DAG across Gradle+SPM+pub+npm in one repo | All | B-05, F-03 | F-03 emits CI YAML; this executes/validates the local DAG |
| P-24-15 | `swift-format-lint-live` | Wire SwiftLint/SwiftFormat live runs behind D-06 | iOS | languages/swift, D-06 | D-06 fixture rules only; live Swift tooling is new |
| P-24-16 | `dart-analyze-gate` | Wire dart analyze + format into D-06/D-08 gates | Flutter | languages/dart, D-06 | Same delta as P-24-15 for Dart |

## Testing (5)

| ID | Capability | Purpose | Stacks | Depends on | Differs from existing |
|---|---|---|---|---|---|
| P-24-17 | `flutter-test-runner` | flutter test + integration_test/Patrol summaries | Flutter | P-24-12, D-04 | D-01/D-02 are Android/iOS only |
| P-24-18 | `rn-test-runner` | Jest/RNTL + Detox/Maestro E2E summaries | RN | P-24-13 | No RN test execution existed |
| P-24-19 | `golden-snapshot-multi` | Golden files (Flutter) + RN snapshots under D-05 thresholds | Flutter, RN | D-05, P-24-08 | D-05 covers Compose/SwiftUI/Maestro; golden/RN snapshot is new |
| P-24-20 | `a11y-audit-multi` | Accessibility audits beyond Android (iOS VoiceOver checks, RN a11y props, Flutter semantics) | All | E1 a11y audit | E1 audit is Android-static; cross-stack a11y is new |
| P-24-21 | `device-matrix-planner` | Plan device/OS matrix + evidence slots per store tier | All | E9 evidence, D-07 | D-07 benchmarks; matrix planning/evidence mapping is new |

## Security (5)

| ID | Capability | Purpose | Stacks | Depends on | Differs from existing |
|---|---|---|---|---|---|
| P-24-22 | `pinning-multiplatform` | Emit pinning configs (OkHttp, URLSession, Dart, RN native) + rotation runbook | All | E-01, F-02 | E-01 checks posture; generating per-stack pinning is new |
| P-24-23 | `secure-storage-adapters` | Concrete Keychain/Keystore/MMkv/Drift-secure adapters per E-06 contract | All | E-06, B-06 | E-06 specifies contract; adapters implement it per stack |
| P-24-24 | `webview-hardening-kit` | Capacitor/WKWebView/Android WebView hardening profiles + CSP | Hybrid web, legacy | E-01, H-03 | E-01 flags WebView risks; kit generates hardened profiles |
| P-24-25 | `plugin-supply-chain-auditor` | Audit Flutter pub / RN native modules / MAUI handlers (pins, licences, CVEs) | Flutter, RN, MAUI | C-05, E-07 | C-05/E-07 cover Gradle/SPM/npm graphs; plugin ecosystems are new |
| P-24-26 | `entitlement-billing-verifier` | Play Billing / StoreKit / RN-IAP entitlement sync + receipt verification specs | All stores | B-01, F-06 | Gaps audit G-13 (0.23): billing had no skill; this closes it |

## Release (4)

| ID | Capability | Purpose | Stacks | Depends on | Differs from existing |
|---|---|---|---|---|---|
| P-24-27 | `flutter-release-lanes` | fastlane lanes for Flutter AAB/IPA + deferred web shells | Flutter | F-01, P-24-12 | F-01 lanes assume Gradle/Xcode outputs; Flutter outputs differ |
| P-24-28 | `eas-release-lanes` | EAS Build/Submit lanes for RN (+ OTA policy gate) | RN | F-01, P-24-13 | No EAS lane existed; OTA gating is new policy surface |
| P-24-29 | `mawi-capacitor-lanes` | Deferred-tier lanes (MAUI + Capacitor) with macOS honesty | MAUI, Capacitor | F-01 | Deferred modules had docs only, no lanes |
| P-24-30 | `ota-update-governance` | Govern RN OTA / shell asset updates (flags, rollback, store policy) | RN, Capacitor | G-02, F-06, H-03 | F-06 governs store rollouts; OTA/shell updates were ungoverned |

## Explicitly not proposed
- MAUI/Capacitor full scaffolders (deferred tier: lanes P-24-29 only, pending A-02 demand).
- New Obj-C authoring capability (maintenance only, per brief).
- Replacements for any 0.23 skill (Phase 5 extends, never duplicates; >20% overlap = reject).

## Approval block
Reply: **APPROVE ALL 30** / **APPROVE WITH CHANGES** (name IDs) / **REDUCE TO <subset>** / **REJECT**.
Phase 5 implements approved items in batches (planning/architecture → build/testing → security/release),
each with full template + verification, live-run where toolchains exist, honest unverified-live otherwise.
