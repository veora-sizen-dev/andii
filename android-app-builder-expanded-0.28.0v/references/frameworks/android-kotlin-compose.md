# Android — Kotlin + Jetpack Compose (primary)

**Language/toolchain:** Kotlin / Jetpack Compose

## When to choose
- New Android apps; adaptive phone/tablet/foldable/TV/Wear targets (E1).
- KMP-shared logic with Compose Android UI (B-02/B-04).

## When NOT to choose
- View-system-only legacy stacks for new features (migrate incrementally).

## Project scaffold
Multi-module Gradle (app + feature + core) per E1 modular-gradle chapter; convention plugins; Threadline reference app is the exemplar.

## Architecture pattern
MVI/UDF (E1): unidirectional data flow, repositories, Hilt DI (E2). Clean layers enforced by B-05.

## State management
Room + DataStore (E2/B-06 schemas); WorkManager sync (H-04); encrypted storage via E-06 Keystore contract.

## Navigation
Navigation 3 typed routes + App Links (E2/H-02); deep-link verification in E-01.

## Networking
Retrofit/Ktor client from C-03 codegen; OkHttp pinning (E-01); RFC9457 errors (E3).

## Local storage
Encrypted Room/DataStore; Keystore-backed secrets (E-06); scoped storage compliance.

## Dependency injection
Hilt modules per feature (E2 templates, B-04 scaffolder).

## Testing
JUnit + Compose instrumented via D-01; Maestro flows (D-05); Macrobenchmark D-07; coverage D-08.

## Security
R8/obfuscation in release, pinning, MASVS E-01, Data Safety E-03, secrets E-02.

## CI/CD
Gradle via C-01 in F-03 workflows; lint gate D-06 (detekt/ktlint).

## Store release
Play App Signing (F-02 custody), AAB bundle via C-04, internal testing + phased rollout F-01/F-06.

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
