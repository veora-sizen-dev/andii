# Kotlin Multiplatform (+ Compose Multiplatform optional)

**Language/toolchain:** Kotlin (KMP/CMP)

## When to choose
- Logic sharing (domain/networking/models/sync) with native UIs (A-02 scoring).
- CMP shared UI only where platform fidelity is verified by D-05 snapshots on both platforms.

## When NOT to choose
- Forcing shared UI where accessibility/performance/native APIs dominate (E8 rule).
- Sharing platform APIs (permissions/signing/lifecycle stay native adapters).

## Project scaffold
B-02 scaffolder: commonMain + androidMain + iosMain expect/actual; Gradle KMP targets androidTarget + iosArm64/iosSimulatorArm64.

## Architecture pattern
Shared domain + data interfaces in commonMain; platform adapters implement expect seams; B-05 forbids shared->platform leakage.

## State management
Shared SQLDelight/Room-equivalent schemas from B-06; platform storage adapters (E-06).

## Navigation
Shared route definitions (H-02 registry) with native navigators per platform.

## Networking
Ktor shared client from C-03; identical error model cross-stack (Phase 2).

## Local storage
Platform secure storage via E-06; shared code never touches Keychain/Keystore directly — adapters do.

## Dependency injection
Manual DI in commonMain (constructor injection); platform DI at composition roots.

## Testing
commonTest vectors D-04 run on Android+iOS+backend; D-01/D-02 platform suites.

## Security
Shared validation/crypto policy; platform hardening E-01 per target.

## CI/CD
C-01 (Android/KMP JVM) + C-02 (iOS native) in F-03; both must pass — evidence never collapsed (E9).

## Store release
Per-platform F-01 lanes from one C-04 bundle build; parity gated by H-01.

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
