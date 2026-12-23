# iOS — Swift + SwiftUI (primary)

**Language/toolchain:** Swift 6 / SwiftUI

## When to choose
- New iOS apps needing full Apple-ecosystem fidelity (WidgetKit, HealthKit, StoreKit, on-device ML).
- Teams with Swift depth or KMP-shared logic behind SwiftUI shells.
- Products where App Review behaviour, accessibility, and platform conventions must be native-exact.

## When NOT to choose
- No macOS/Xcode capacity (iOS builds require macOS + Xcode — hard constraint).
- UI must be authored once for web+mobile with no native shell (prefer hybrid-web skill H-03 counterpart).

## Project scaffold
SPM feature packages (B-03) inside an Xcode app target: App entry, feature modules, core services. Tuist optional for generated projects; direct .xcodeproj acceptable when pinned in CI.

## Architecture pattern
MVVM (ObservableObject/@Observable) for feature modules; Clean boundaries: Domain (pure Swift) <- Data (Keychain/Core Data/URLSession) <- Presentation (SwiftUI). Coordinators own navigation stacks.

## State management
SwiftData/Core Data for persistence; @Observable view models; Keychain via E-06 contract for secrets. No secrets in UserDefaults.

## Navigation
NavigationStack + typed routes (mirror Android Nav3 route registry, H-02); deep links via Universal Links (AASA).

## Networking
URLSession + async/await, OpenAPI-generated client (C-03); RFC9457 error decoding shared with backend (E3).

## Local storage
Keychain (E-06), App Group shared container only for extensions. Permissions declared in Privacy Manifest (E-03).

## Dependency injection
Constructor injection + environment values; SPM package boundaries enforce direction (B-05).

## Testing
Swift Testing + XCTest/XCUITest via D-02; snapshot previews via D-05; coverage via D-08.

## Security
TLS pinning (E-01), certificate/transparency checks, secrets scanner E-02, MASVS hardening E-01, privacy manifest E-03.

## CI/CD
Xcode Cloud or GitHub Actions macos runners via F-03; C-02 runner; signing via F-02 (certificates/provisioning profiles, App Store Connect API keys by env name only).

## Store release
TestFlight internal/external via F-01 fastlane lane; phased rollout F-06; App Store review checklist in module README.

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
