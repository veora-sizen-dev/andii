---
name: android-version-compat-matrix
description: Use when checking an Android project's version alignment (Kotlin/Compose/AGP/Gradle/Android 17). Skill ID X-04 (Build). Integrates with: Operationalizes references/integration/compatibility-matrix.json per project; consumed by C-06 sdk-upgrade-migrator.
---

# X-04 · android-version-compat-matrix

## Purpose

Validate a project's pinned versions against the verified compatibility matrix (Kotlin 2.5.0 stable / 2.4.x line, Compose 1.13.1 stable, AGP 9.0.1 stable with built-in Kotlin, compileSdk for Android 17) and flag drift. Engine floors are conservative minima (Kotlin >=2.0.0, Compose BOM >=2026.01.00, AGP >=9.0.0); SOURCES.md records the latest verified stables — re-verify pins at implementation time.

## Inputs / Outputs

**Inputs**
- `project{kotlin,compose_bom,agp,gradle,compile_sdk,min_sdk}`

**Outputs**
- `compat-report.json`

## Prerequisites

- Project version catalog or build files; SOURCES.md rows are the reference (verified 2026-12-23)

## Steps

1. Validate all five versions present
2. Compare each against SOURCES.md verified floors
3. Flag AGP 9 built-in-Kotlin migration needs
4. Emit drift report

Run it (from the package root):

```bash
python3 skills/build/android-version-compat-matrix/scripts/run.py --help
python3 skills/build/android-version-compat-matrix/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when every version meets the verified floor; drift enumerated.

## Failure modes

Missing version -> BLOCKED. Below-floor -> NEEDS_WORK naming the component.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Operationalizes references/integration/compatibility-matrix.json per project; consumed by C-06 sdk-upgrade-migrator. Language/framework packs: languages/kotlin. Overlap check: Compatibility matrix was documentation only; no per-project checker existed.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

kotlin 2.5.0, Compose 1.13.1, AGP 9.0.1, gradle 9.1+, compileSdk 36 -> READY (illustrative pins at verified stables).

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_android_version_compat_matrix.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/android/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
