---
name: privacy-manifest-generator
description: Use when preparing store privacy declarations (Apple Privacy Manifest, Google Data Safety) for review. Skill ID E-03 (Security & privacy). Integrates with: C-05 dependency graph, E-01 hardening, F-01 store lanes.
---

# E-03 · privacy-manifest-generator

## Purpose

Emit iOS Privacy Manifest and Android Data-Safety answers from a data-collection inventory.

## Inputs / Outputs

**Inputs**
- `inventory JSON: data types collected/shared, purposes, tracking, SDK list`

**Outputs**
- `PrivacyInfo.xcprivacy (plist text), data-safety.json + answers.md`

## Prerequisites

- Inventory must declare every collected type; unknown SDKs flagged

## Steps

1. Validate inventory completeness (every entry: type, purpose, linked-to-user, tracking)
2. Emit PrivacyInfo.xcprivacy with accessed-API reasons from SDK list
3. Emit Data Safety JSON + human answers aligned field-by-field
4. Flag undeclared SDKs found in C-05 graph if supplied

Run it (from the package root):

```bash
python3 skills/security/privacy-manifest-generator/scripts/run.py --help
python3 skills/security/privacy-manifest-generator/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Both artifacts emitted and mutually consistent; completeness explicit.

## Failure modes

Inventory entry missing purpose -> BLOCKED naming it. Empty inventory -> BLOCKED (implausible pass refused).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: C-05 dependency graph, E-01 hardening, F-01 store lanes

## Example

Inventory: email(essential), analytics-id(no tracking) -> xcprivacy + data-safety with 2 types.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_privacy_manifest_generator.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
