# TypeScript / JavaScript — language pack (0.24.0)

**Pinned:** TypeScript 5.x (Node 20+) · **Package manager:** npm/pnpm (pin one per repo)
**Linters:** ESLint (flat config) · **Formatters:** Prettier

## Idiomatic style
- strict: true; noUncheckedIndexedAccess where feasible.
- Prefer unknown over any; narrow at boundaries.
- ESM modules; explicit return types on public APIs.

## Common pitfalls
- any leakage from JSON/native bridges.
- Floating promises (lint: no-floating-promises).
- Storing tokens in web storage (E-06 BLOCKS for sensitive flows).

## Concurrency
- Single-threaded event loop: never block; workers for CPU
- AbortSignal propagation for cancellable IO.

## Memory
- Detach listeners/timers; WeakRef only with WeakMap patterns understood.
- Bridge objects: minimise JS↔native crossings (RN).

## Null-safety
- strictNullChecks; optional chaining at external boundaries only.

## Lint / format / test
- Lint: ESLint (flat config)
- Format: Prettier
- Test: npm test (Jest/Vitest) — RN: jest + RNTL; Capacitor: vitest + playwright (Phase 4)
- Gate skill: D-06 (lint-format-gate) + D-08 (coverage)

## OS notes
All OSes for web/RN-JS; native iOS builds (RN/Capacitor) require macOS + Xcode.

## Verify
Run `scripts/verify-env.sh` (or `.py` fallback). Missing toolchains FAIL with install hints — never a silent pass.
