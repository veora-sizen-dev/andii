---
name: device-matrix-planner
description: Use when planning the device/OS test matrix with evidence slots per store tier. Skill ID P-24-21 (Testing). Integrates with: Planning arm over D-07 performance-benchmark-runner; evidence slots feed E9 release-evidence gate.
---

# P-24-21 · device-matrix-planner

## Purpose

Plan a device/OS matrix (tiers, OS versions, orientations) with evidence slots mapped to store requirements.

## Inputs / Outputs

**Inputs**
- `min_android, min_ios, tiers[{name,devices[],os_versions[]}]`

**Outputs**
- `device-matrix.json + device-matrix.md`

## Prerequisites

- Minimum OS targets from the compatibility matrix

## Steps

1. Validate tiers/devices present
2. Check matrix covers min_android/min_ios floors
3. Assign evidence slots per tier
4. Emit matrix with coverage notes

Run it (from the package root):

```bash
python3 skills/testing/device-matrix-planner/scripts/run.py --help
python3 skills/testing/device-matrix-planner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every tier has devices and OS versions; floors covered or flagged NEEDS_WORK.

## Failure modes

Tier without devices -> BLOCKED. Uncovered floor -> NEEDS_WORK naming it.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Planning arm over D-07 performance-benchmark-runner; evidence slots feed E9 release-evidence gate. Language/framework packs: references/integration/compatibility-matrix.json. Overlap check: D-07 benchmarks; matrix planning/evidence mapping is new..

## Example

Tiers[budget: Android 8/API26, mainline: Android 14/API34 + iOS 17] -> matrix READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_device_matrix_planner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
