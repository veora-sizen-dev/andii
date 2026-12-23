---
name: eas-release-lanes
description: Use when releasing React Native apps via EAS Build/Submit with an OTA policy gate. Skill ID P-24-28 (Deployment). Integrates with: EAS arm of F-01 over P-24-13 outputs; policy consumed by P-24-30 governance.
---

# P-24-28 · eas-release-lanes

## Purpose

Generate EAS Build/Submit profiles with update-channel policy gates (OTA only from gated lanes).

## Inputs / Outputs

**Inputs**
- `app_name, profiles[], channels[]`

**Outputs**
- `eas.json + lanes-manifest.json`

## Prerequisites

- RN project from P-24-02; signing per F-02

## Steps

1. Validate profiles/channels
2. Emit eas.json build/submit profiles
3. Gate OTA channels behind release profiles
4. Write manifest

Run it (from the package root):

```bash
python3 skills/deployment/eas-release-lanes/scripts/run.py --help
python3 skills/deployment/eas-release-lanes/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every channel maps to a profile; OTA from dev profiles BLOCKED by policy.

## Failure modes

Channel without profile -> BLOCKED. Ungated OTA -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

EAS arm of F-01 over P-24-13 outputs; policy consumed by P-24-30 governance. Language/framework packs: languages/typescript. Overlap check: No EAS lane existed; OTA gating is new policy surface..

## Example

profiles[development,preview,production] channels[production] -> eas.json READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_eas_release_lanes.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
