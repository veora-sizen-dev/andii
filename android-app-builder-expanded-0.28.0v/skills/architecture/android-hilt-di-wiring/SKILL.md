---
name: android-hilt-di-wiring
description: Use when wiring Hilt dependency injection into a Compose app (modules, scopes, tests). Skill ID X-01 (Architecture). Integrates with: Consumes B-04 android-feature-module-scaffolder; DI rules enforced alongside B-05 module-boundary-enforcer.
---

# X-01 · android-hilt-di-wiring

## Purpose

Design and emit a Hilt DI plan: application/singleton modules, feature scopes, constructor injection points, and test overrides.

## Inputs / Outputs

**Inputs**
- `modules[{name,scope,provides[]}], injections[{target,dependencies[]}]`

**Outputs**
- `hilt-plan.json + hilt-plan.md`

## Prerequisites

- Android Kotlin/Compose project (B-04 output preferred); references/android/README.md read

## Steps

1. Validate module scopes (singleton|activity|viewmodel|feature)
2. Check every injection dependency is provided by some module
3. Flag singleton-scoped provides of activity-bound types
4. Emit plan with test-override guidance

Run it (from the package root):

```bash
python3 skills/architecture/android-hilt-di-wiring/scripts/run.py --help
python3 skills/architecture/android-hilt-di-wiring/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when every injected dependency resolves and no scope leaks.

## Failure modes

Unresolved dependency -> BLOCKED naming it. Scope leak -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes B-04 android-feature-module-scaffolder; DI rules enforced alongside B-05 module-boundary-enforcer. Language/framework packs: languages/kotlin. Overlap check: No DI skill existed (Hilt count 0 in 0.26 audit); B-05 checks boundaries, never wires DI.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

Modules[NetworkModule singleton provides OkHttp], injections[JobsViewModel<-Repository] -> READY plan.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_android_hilt_di_wiring.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/android/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
