---
name: sdk-upgrade-migrator
description: Use when upgrading Android SDK/AGP/Kotlin or iOS/Swift toolchains safely. Skill ID C-06 (Build & code generation). Integrates with: C-01, C-02, E1 version matrix (references/ui-ux/README).
---

# C-06 · sdk-upgrade-migrator

## Purpose

Plan and apply SDK/dependency upgrades (compileSdk, AGP, Xcode, Swift) with rollback points.

## Inputs / Outputs

**Inputs**
- `current versions JSON, target versions JSON, project dir`

**Outputs**
- `upgrade-plan.md (steps, breaking changes, rollback), applied edits (--apply) with backup`

## Prerequisites

- Version pins recorded; --apply requires backup dir writable

## Steps

1. Diff current vs target; flag breaking-change pairs from built-in matrix
2. Emit ordered plan with verification task per step (C-01/C-02)
3. --apply: backup files, edit version pins only, emit diff summary
4. Rollback = restore backup + re-emit plan state

Run it (from the package root):

```bash
python3 skills/build/sdk-upgrade-migrator/scripts/run.py --help
python3 skills/build/sdk-upgrade-migrator/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Plan covers every changed pin; apply touches only version files; backup verified.

## Failure modes

Unknown version pair -> NEEDS_WORK 'unverified pair'. Apply without backup -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: C-01, C-02, E1 version matrix (references/ui-ux/README)

## Example

compileSdk 34->35, AGP 8.3->8.5: plan with 4 steps + ':app:testDebugUnitTest' gate; dry-run edits nothing.

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_sdk_upgrade_migrator.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
