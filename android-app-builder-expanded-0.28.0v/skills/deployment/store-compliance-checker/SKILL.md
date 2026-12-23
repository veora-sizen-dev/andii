---
name: store-compliance-checker
description: Use when auditing a whole store submission bundle before upload. Skill ID P-24-05 (Deployment). Integrates with: Consumes E-03 privacy-manifest-generator; feeds F-01 store-release-lanes gate.
---

# P-24-05 · store-compliance-checker

## Purpose

Check a submission bundle against per-store compliance requirements (privacy manifest, data-safety, permissions, billing, families) and list every gap.

## Inputs / Outputs

**Inputs**
- `store (play|appstore), declarations{privacy_manifest,data_safety,permissions[],billing,families}`

**Outputs**
- `compliance-report.json`

## Prerequisites

- Store chosen; declarations gathered from E-03 outputs

## Steps

1. Validate store and declarations present
2. Apply per-store required checks
3. List missing declarations as findings
4. Verdict READY only when no gaps

Run it (from the package root):

```bash
python3 skills/deployment/store-compliance-checker/scripts/run.py --help
python3 skills/deployment/store-compliance-checker/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY requires all required declarations true; gaps are enumerated, never silently passed.

## Failure modes

Unknown store -> BLOCKED. Missing declarations -> NEEDS_WORK with the gap list.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes E-03 privacy-manifest-generator; feeds F-01 store-release-lanes gate. Language/framework packs: n/a (process). Overlap check: E-03 generates declarations; this audits the complete bundle incl. billing/families..

## Example

Play bundle missing data_safety -> NEEDS_WORK [data_safety].

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_store_compliance_checker.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
