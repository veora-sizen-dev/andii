---
name: shared-test-vectors
description: Use when the same behaviour (validation, sync, pricing) must hold identically on all platforms. Skill ID D-04 (Testing & quality). Integrates with: E8 shared-contract layer; feeds H-01 parity; counterparts D-01/D-02.
---

# D-04 · shared-test-vectors

## Purpose

Author and run identical JSON test vectors on Android, iOS, and backend.

## Inputs / Outputs

**Inputs**
- `vectors JSON: cases with input + expected per platform capability`

**Outputs**
- `vector-report.json (per-case per-platform results in fixture mode), vectors schema`

## Prerequisites

- Vectors file; platform runners optional (fixture evaluator built in)

## Steps

1. Validate vector schema (id, input, expected, platforms)
2. Evaluate expected outcomes with built-in fixture rules (offline)
3. Emit per-platform matrix; flag divergent expectations
4. Optionally hand cases to D-01/D-02 harnesses (documented)

Run it (from the package root):

```bash
python3 skills/testing/shared-test-vectors/scripts/run.py --help
python3 skills/testing/shared-test-vectors/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Matrix complete; divergences explicit; schema violations BLOCKED.

## Failure modes

Duplicate case id -> BLOCKED. Platform expectation missing -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E8 shared-contract layer; feeds H-01 parity; counterparts D-01/D-02

## Example

Vector: discount calc 10% over 100 -> 90 on android/ios/backend; one platform expects 89 -> divergence flagged.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_shared_test_vectors.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
