# Flutter (Dart)

**Language/toolchain:** Dart / Flutter

## When to choose
- Single-codebase UI (mobile + optional web/desktop) with custom design fidelity.
- Teams with Dart/Flutter depth accepting platform-channel seams for native APIs.

## When NOT to choose
- Deep native-platform integration on every feature (channel sprawl).
- Assuming iOS build possible without macOS+Xcode (same hard constraint).

## Project scaffold
flutter create app; feature folders (data/domain/presentation) mirroring B-06 layering; platform channels in android/ios folders behind Dart interfaces.

## Architecture pattern
MVVM/Riverpod or Bloc (pick one per project, record in ADR via A-02); Clean-ish layers matching Phase 2 shared rules.

## State management
Drift/SQLite + secure storage plugin behind E-06-style adapter interface (audit plugin pinning via C-05/E-07).

## Navigation
go_router typed routes mapped to H-02 registry; deep links via uni_links/app_links with AASA/assetlinks twins.

## Networking
Dio/http from OpenAPI codegen (extend C-03 with Dart generator when live); RFC9457 decoding.

## Local storage
flutter_secure_storage adapter only after E-07 licence/pin review; platform permissions native.

## Dependency injection
get_it/riverpod providers at composition root; interfaces for channel-backed services.

## Testing
flutter test unit/widget; patrol/integration_test for E2E (proposed capability, Phase 4); D-05 golden files.

## Security
Pinning via security-context overrides reviewed in E-01; secrets E-02; privacy E-03 per store.

## CI/CD
F-03 workflow with subosito/flutter-action (pin version); iOS lane needs macos runner (C-02 honesty applies).

## Store release
F-01 fastlane lanes work for Flutter builds (IPA/AAB outputs); signing F-02 identical custody.

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
