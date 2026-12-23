---
name: dependency-license-clearance
description: Use when clearing third-party licences before shipping (beyond E10 declared strings). Skill ID E-07 (Security & privacy). Integrates with: E10 supply_chain_policy.py, C-05 scanner; Protocol Phase 2 trust rules.
---

# E-07 · dependency-license-clearance

## Purpose

Resolve licences for every dependency and gate distribution with obligations report.

## Inputs / Outputs

**Inputs**
- `dependency list JSON (name, version, declared licence), optional local licence texts dir`

**Outputs**
- `license-report.json (per-dep licence, obligations, verdict), obligations.md`

## Prerequisites

- Dependency list from C-05 graph; texts optional (absence = 'unresolved' not pass)

## Steps

1. Normalise licence IDs (SPDX expressions)
2. Classify: permissive / copyleft / proprietary / unknown
3. Unknown or deny-listed (GPL in app bundle without review) -> gate
4. Emit obligations per dep (notice, attribution, source offer)

Run it (from the package root):

```bash
python3 skills/security/dependency-license-clearance/scripts/run.py --help
python3 skills/security/dependency-license-clearance/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every dep classified; unknowns explicit; verdict follows policy list.

## Failure modes

Unknown licence -> NEEDS_WORK (BLOCKED under --strict). Deny-list hit -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E10 supply_chain_policy.py, C-05 scanner; Protocol Phase 2 trust rules

## Example

Deps: MIT, Apache-2.0, GPL-3.0(deny) -> BLOCKED on GPL with obligations for the other two.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_dependency_license_clearance.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
