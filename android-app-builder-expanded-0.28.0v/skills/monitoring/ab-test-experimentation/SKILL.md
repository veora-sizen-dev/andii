---
name: ab-test-experimentation
description: Use when designing or concluding experiments measured through G-01/G-02 instrumentation. Skill ID G-05 (Monitoring, analytics & engagement). Integrates with: G-01 taxonomy, G-02 flags, A-01 success metrics.
---

# G-05 · ab-test-experimentation

## Purpose

Run the A/B test lifecycle: hypothesis, assignment, metrics, and decision record.

## Inputs / Outputs

**Inputs**
- `experiment spec JSON: hypothesis, variants, primary metric, min sample/duration`

**Outputs**
- `experiment.json, decision-record template, assignment contract`

## Prerequisites

- Primary metric must exist in G-01 taxonomy; flags via G-02

## Steps

1. Validate metric in taxonomy; variants sum correctly
2. Emit assignment contract (sticky, platform-consistent bucketing)
3. Decision rules: ship/kill/extend thresholds pre-registered
4. Decision record template with guardrail metrics

Run it (from the package root):

```bash
python3 skills/monitoring/ab-test-experimentation/scripts/run.py --help
python3 skills/monitoring/ab-test-experimentation/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Metric resolvable; thresholds pre-registered; bucketing sticky across platforms.

## Failure modes

Metric not in taxonomy -> BLOCKED. No guardrail -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: G-01 taxonomy, G-02 flags, A-01 success metrics

## Example

Hypothesis: one-tap reorder +5% -> experiment.json with variants A/B, primary=order_rate.

## Test / dry-run

```bash
python3 -m pytest tests/skills/monitoring/test_ab_test_experimentation.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
