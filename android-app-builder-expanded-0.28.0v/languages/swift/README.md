# Swift — language pack (0.24.0)

**Pinned:** Swift 6.0 (Xcode 16) · **Package manager:** SPM (Swift Package Manager)
**Linters:** SwiftLint (.swiftlint.yml) · **Formatters:** SwiftFormat (.swiftformat)

## Idiomatic style
- Prefer structs/value semantics; reference types only for identity/shared mutable state.
- Strong typing over Any; no force-unwrap in shipped paths (lint-enforced).
- Sendable/actor isolation for shared mutable state; avoid data races by construction.

## Common pitfalls
- Force-unwraps and IUOs crashing in release.
- Retain cycles in closures (capture lists).
- Main-thread UI work off the main actor.
- Implicitly-unwrapped optionals from storyboards/legacy.

## Concurrency
- async/await + actors; @MainActor only at UI boundary.
- Never block cooperative pools (no DispatchSemaphore waits).
- Sendable violations are errors in Swift 6 mode — fix, don't suppress.

## Memory
- ARC: weak/unowned deliberately; audit retain cycles in long-lived closures.
- Value semantics default; class identity documented when used.

## Null-safety
- Optionals model absence; nil-coalescing/defaults at boundaries.
- Noforce-cast external data.

## Lint / format / test
- Lint: SwiftLint (.swiftlint.yml)
- Format: SwiftFormat (.swiftformat)
- Test: swift test (SPM) / xcodebuild test (app) — macOS+Xcode required for iOS targets
- Gate skill: D-06 (lint-format-gate) + D-08 (coverage)

## OS notes
iOS builds require macOS + Xcode. Linux can run pure-Swift SPM probes only.

## Verify
Run `scripts/verify-env.sh` (or `.py` fallback). Missing toolchains FAIL with install hints — never a silent pass.
