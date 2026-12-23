---
name: kmp-shared-module-scaffolder
description: Use when creating shared Kotlin code for Android and iOS (KMP) with native escape hatches. Skill ID B-02 (Architecture & contracts). Integrates with: E8 hybrid-mobile architecture + compatibility-matrix.json; E2 android-saas contracts; feeds H-01.
---

# B-02 · kmp-shared-module-scaffolder

## Purpose

Scaffold a Kotlin Multiplatform shared module with commonMain/androidMain/iosMain expect/actual seams.

## Inputs / Outputs

**Inputs**
- `module spec JSON: module name, package, capabilities (each: shared/android/ios)`

**Outputs**
- `Directory tree: build.gradle.kts, commonMain sources, androidMain/iosMain actuals, README`

## Prerequisites

- Target dir empty or --force; Kotlin/Native toolchain NOT required for scaffold (dry-run safe)

## Steps

1. Validate spec: every capability declares parity class
2. Emit Gradle KMP skeleton with androidTarget + iosArm64/iosSimulatorArm64
3. Generate expect declarations + androidMain/iosMain actual stubs
4. Emit parity manifest consumed by H-01

Run it (from the package root):

```bash
python3 skills/architecture/kmp-shared-module-scaffolder/scripts/run.py --help
python3 skills/architecture/kmp-shared-module-scaffolder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Tree created; expect/actual pairs complete; parity manifest lists every capability.

## Failure modes

Capability without parity class -> BLOCKED. Non-empty target without --force -> BLOCKED (no overwrite).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E8 hybrid-mobile architecture + compatibility-matrix.json; E2 android-saas contracts; feeds H-01

## Example

Spec: module 'sync', capabilities [queue:shared, keystore:platform]. Output: 9 files incl. SyncQueue.kt expect + 2 actuals.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_kmp_shared_module_scaffolder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
