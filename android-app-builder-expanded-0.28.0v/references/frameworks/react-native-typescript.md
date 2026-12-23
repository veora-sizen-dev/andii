# React Native (TypeScript)

**Language/toolchain:** TypeScript / React Native (New Architecture preferred)

## When to choose
- JS/TS teams; Expo or bare workflow with native modules only where channels/TurboModules justify them.
- Web-adjacent teams reusing TS domain code (with H-03 shell rules for web).

## When NOT to choose
- Native-heavy features without module owners (TurboModule/native-module cost).
- Old-architecture RN for new projects (record ADR exception via A-02).

## Project scaffold
Expo (managed) or bare RN CLI; feature folders; native modules in android/ios behind TS interfaces (Phase 2 interop).

## Architecture pattern
MVVM-ish hooks + stores (Zustand/Redux Toolkit — one per project); domain layer pure TS shared with backend contracts B-01.

## State management
MMKV/SQLite adapters behind repository interfaces (B-06); secure storage via expo-secure-store/keychain adapters (E-06 contract).

## Navigation
React Navigation linking config generated from H-02 registry (single source).

## Networking
Fetch/axios client from C-03 TS generation; identical error envelope decoding.

## Local storage
SecureStore/Keychain/Keystore adapters; never AsyncStorage for secrets (E-06 BLOCKS).

## Dependency injection
Context/provider composition; native-module interfaces injected at roots.

## Testing
Jest + React Native Testing Library; Detox/Maestro E2E (Phase 4 proposal); D-05 snapshots.

## Security
Pinning via native config (E-01); Hermes considerations; E-02/E-03 gates identical.

## CI/CD
EAS Build or F-03 GitHub Actions (android ubuntu, ios macos); C-01/C-02 honesty for iOS.

## Store release
F-01 lanes (EAS/fastlane); OTA updates (Expo Updates) gated by F-06 flags — store-policy review required.

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
