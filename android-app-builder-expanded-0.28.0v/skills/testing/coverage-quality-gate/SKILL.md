---
name: coverage-quality-gate
description: Use when gating merges/releases on coverage floors per Gradle/SPM/backend module. Skill ID D-08 (Testing & quality). Integrates with: D-01, D-02; A-03 milestone exit tests; F-03 CI.
---

# D-08 · coverage-quality-gate

## Purpose

Enforce line/branch coverage and duplication thresholds per module.

## Inputs / Outputs

**Inputs**
- `coverage summary JSON (module -> line/branch %) or JaCoCo/xcresult summaries, thresholds JSON`

**Outputs**
- `coverage-report.json (per-module vs threshold, verdict)`

## Prerequisites

- Coverage summaries must exist (produced by D-01/D-02 live runs or CI)

## Steps

1. Load summaries + thresholds (defaults stated)
2. Compare per module; aggregate weighted totals
3. Flag modules below floor; never average away a failing module
4. Emit verdict + remediation list (lowest modules first)

Run it (from the package root):

```bash
python3 skills/testing/coverage-quality-gate/scripts/run.py --help
python3 skills/testing/coverage-quality-gate/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every module verdicted; missing summary = BLOCKED 'no evidence'.

## Failure modes

No summaries -> BLOCKED. Malformed % -> BLOCKED naming module.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: D-01, D-02; A-03 milestone exit tests; F-03 CI

## Example

app=82% (floor 80 PASS), billing=61% (floor 70 FAIL) -> BLOCKED listing billing.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_coverage_quality_gate.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
