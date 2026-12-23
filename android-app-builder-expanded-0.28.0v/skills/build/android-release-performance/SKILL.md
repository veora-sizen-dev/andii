---
name: android-release-performance
description: Use when preparing an Android release build (R8, Baseline Profiles, AAB, startup budgets). Skill ID X-03 (Build). Integrates with: Release arm over C-01 gradle-build-runner and C-04 artifact-packager; budgets feed D-07 performance-benchmark-runner.
---

# X-03 · android-release-performance

## Purpose

Emit a release-readiness plan: R8/ProGuard rules review, Baseline Profile generation steps, AAB bundle config, and startup/size budgets.

## Inputs / Outputs

**Inputs**
- `app{min_sdk,target_sdk}, r8{enabled,keep_rules[]}, baseline{generate,profile_targets[]}, budgets{startup_ms,max_aab_mb}`

**Outputs**
- `release-perf-plan.json + release-perf-plan.md`

## Prerequisites

- Gradle project (C-01); references/android/README.md read. Live profile generation needs a device/emulator (dry-run here).

## Steps

1. Validate SDK levels (min>=24 per package floor)
2. Require R8 enabled for release with keep rules
3. Require baseline targets for release
4. Check budgets sane and emit plan

Run it (from the package root):

```bash
python3 skills/build/android-release-performance/scripts/run.py --help
python3 skills/build/android-release-performance/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with R8 on, baseline targets declared, budgets set.

## Failure modes

R8 off in release -> NEEDS_WORK (size/security). No baseline targets -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Release arm over C-01 gradle-build-runner and C-04 artifact-packager; budgets feed D-07 performance-benchmark-runner. Language/framework packs: languages/kotlin. Overlap check: C-04 packages artifacts; R8/Baseline/startup-budget planning did not exist (counts 0).. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

minSdk 24 target 36, R8 on, baseline[JobsList], budgets 2000ms/50MB -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_android_release_performance.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/android/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
