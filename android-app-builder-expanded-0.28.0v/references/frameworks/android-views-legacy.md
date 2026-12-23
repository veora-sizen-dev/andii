# Android — View-based UI (legacy)

**Language/toolchain:** Kotlin/Java Views + XML

## When to choose
- Maintaining View/XML codebases; Compose migration in slices (interoperability via ComposeView).

## When NOT to choose
- New screens (use Compose module).

## Project scaffold
Existing Gradle project; new features as Compose islands where feasible.

## Architecture pattern
MVVM with LiveData/StateFlow bridges; repository layer identical to E2.

## State management
Room/DataStore as E2; lifecycle-aware observers.

## Navigation
Navigation Component deep links must match H-02 registry exactly.

## Networking
Same C-03 clients as Compose module.

## Local storage
Same E-06 contract.

## Dependency injection
Hilt as E2.

## Testing
Espresso/View tests via D-01; migrate assertions to Compose test APIs when migrating.

## Security
Same E-01/E-02/E-03; audit WebView usage strictly (E-01).

## CI/CD
Same C-01/F-03 pipeline.

## Store release
Same F-01/F-02 Play lanes.

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
