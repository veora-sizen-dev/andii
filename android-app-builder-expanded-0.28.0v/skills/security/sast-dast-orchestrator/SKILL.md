---
name: sast-dast-orchestrator
description: Use when executing security testing beyond checklists (code scan + runtime probes in fixture/live modes). Skill ID E-04 (Security & privacy). Integrates with: E3 ch.13 security testing (guidance), D-06 lint gate pattern.
---

# E-04 · sast-dast-orchestrator

## Purpose

Run SAST and backend/mobile DAST suites and normalise findings into one gated report.

## Inputs / Outputs

**Inputs**
- `targets JSON (repo dirs, base URLs), mode fixture|live`

**Outputs**
- `security-report.json (SAST+DAST findings normalised, severities, verdict)`

## Prerequisites

- Fixture mode offline; live DAST needs authorised target URL (refuses localhost-prod ambiguity warnings)

## Steps

1. Fixture: built-in rules over sample sources (SQL concat, weak crypto markers, verbose errors)
2. Live: invoke configured scanners if present; absent = labelled skip
3. Normalise to common finding schema; dedupe
4. Gate by severity thresholds

Run it (from the package root):

```bash
python3 skills/security/sast-dast-orchestrator/scripts/run.py --help
python3 skills/security/sast-dast-orchestrator/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Findings normalised with rule+location; skips explicit; verdict follows thresholds.

## Failure modes

Live target unreachable -> BLOCKED unverified-live. Critical fixture finding -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E3 ch.13 security testing (guidance), D-06 lint gate pattern

## Example

Fixture source with string-concat SQL -> HIGH finding 'sql-concat', verdict BLOCKED.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_sast_dast_orchestrator.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
