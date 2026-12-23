---
name: requirements-traceability
description: Use when auditing that requirements are designed, tested, and evidenced end to end. Skill ID A-04 (Planning & product definition). Integrates with: A-01, E9 release-evidence gate (evidence records), D-03 contract tests.
---

# A-04 · requirements-traceability

## Purpose

Link every acceptance criterion to design elements, test cases, and evidence records.

## Inputs / Outputs

**Inputs**
- `requirements.json, design index (JSON), test index (JSON), evidence index (JSON)`

**Outputs**
- `traceability matrix (JSON+MD), coverage report with orphan list`

## Prerequisites

- A-01 requirements.json; other indexes may be empty (reported as gaps)

## Steps

1. Index criteria IDs from requirements
2. Join design/test/evidence records by criterion ID
3. Report covered, partially covered, and orphan criteria
4. Emit matrix + coverage percentage

Run it (from the package root):

```bash
python3 skills/planning/requirements-traceability/scripts/run.py --help
python3 skills/planning/requirements-traceability/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Report lists every criterion with its links; coverage % computed; orphans explicit.

## Failure modes

requirements.json missing -> BLOCKED. Empty downstream indexes -> NEEDS_WORK (not a silent pass).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: A-01, E9 release-evidence gate (evidence records), D-03 contract tests

## Example

14 criteria: 11 fully traced, 2 missing tests, 1 missing evidence -> NEEDS_WORK with IDs.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_requirements_traceability.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
