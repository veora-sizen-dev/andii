# Dart — language pack (0.24.0)

**Pinned:** Dart 3.5 (Flutter 3.24+) · **Package manager:** pub
**Linters:** dart analyze (analysis_options.yaml) · **Formatters:** dart format

## Idiomatic style
- Sound null-safety always; no dynamic in domain code.
- Prefer final/const; records/patterns for DTOs.
- One state-management approach per project (recorded ADR).

## Common pitfalls
- Dynamic leaking from JSON without guards.
- BuildContext across async gaps (use mounted checks).
- Channel payloads unversioned.

## Concurrency
- Isolates for CPU work; async/await with cancellation awareness.
- No shared-memory assumptions across isolates.

## Memory
- Dispose controllers/streams/subscriptions.
- Avoid global mutable singletons.

## Null-safety
- Required vs optional named params explicit.
- Late vars only with proven init order.

## Lint / format / test
- Lint: dart analyze (analysis_options.yaml)
- Format: dart format
- Test: flutter test / dart test
- Gate skill: D-06 (lint-format-gate) + D-08 (coverage)

## OS notes
Android builds on macOS/Linux/Windows; iOS builds require macOS + Xcode.

## Verify
Run `scripts/verify-env.sh` (or `.py` fallback). Missing toolchains FAIL with install hints — never a silent pass.
