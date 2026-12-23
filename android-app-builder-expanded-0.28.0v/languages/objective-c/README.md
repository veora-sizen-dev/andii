# Objective-C (maintenance) — language pack (0.24.0)

**Pinned:** Obj-C (ARC) via Xcode 16 clang · **Package manager:** SPM binary / CocoaPods (pinned, legacy only)
**Linters:** clang-format (.clang-format) · **Formatters:** clang-format

## Idiomatic style
- Maintenance/interop only: no new Obj-C features without ADR.
- nullability annotations (nonnull/nullable) on headers.
- ARC always; no manual retain/release in new edits.

## Common pitfalls
- Nil messaging hiding bugs (returns 0 silently).
- Retain cycles via blocks (capture lists).
- Mixing MRC legacy files with ARC targets.

## Concurrency
- GCD queues explicit; main queue for UI.
- No synchronous network on main queue.

## Memory
- Strong/weak properties deliberate; @autoreleasepool in loops.
- Dealloc audits for observers.

## Null-safety
- NS_ASSUME_NONNULL regions; nullable returns documented.

## Lint / format / test
- Lint: clang-format (.clang-format)
- Format: clang-format
- Test: XCTest via xcodebuild test — macOS+Xcode required
- Gate skill: D-06 (lint-format-gate) + D-08 (coverage)

## OS notes
macOS + Xcode only. On Linux/Windows this pack verifies as unavailable (honest FAIL with reason).

## Verify
Run `scripts/verify-env.sh` (or `.py` fallback). Missing toolchains FAIL with install hints — never a silent pass.
