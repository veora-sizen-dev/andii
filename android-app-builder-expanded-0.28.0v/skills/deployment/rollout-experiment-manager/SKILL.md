---
name: rollout-experiment-manager
description: Use when ramping a release gradually with automatic halt/rollback criteria. Skill ID F-06 (Deployment & release). Integrates with: G-01 crash/analytics, G-02 flags, G-04 SLO/alerts, F-01 lanes.
---

# F-06 · rollout-experiment-manager

## Purpose

Manage phased rollouts, kill switches, and rollback triggers tied to monitoring signals.

## Inputs / Outputs

**Inputs**
- `rollout spec JSON: stages %, halt metrics/thresholds, flag keys`

**Outputs**
- `rollout-plan.json (stages, gates, triggers), halt-rules.md`

## Prerequisites

- G-01/G-02 instrumentation declared; thresholds numeric

## Steps

1. Validate stages ascending, halt metrics present
2. Emit stage plan with entry/exit criteria per stage
3. Wire triggers to G-04 signals by name
4. Rollback path per stage (store halt + flag kill + previous bundle)

Run it (from the package root):

```bash
python3 skills/deployment/rollout-experiment-manager/scripts/run.py --help
python3 skills/deployment/rollout-experiment-manager/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Stages monotonic; every stage has exit criteria + rollback; triggers reference real signals.

## Failure modes

No halt metric -> BLOCKED (ungated rollout refused). Non-monotonic stages -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: G-01 crash/analytics, G-02 flags, G-04 SLO/alerts, F-01 lanes

## Example

Stages 5/25/100, halt if crash-free<99.5% -> plan with per-stage criteria.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_rollout_experiment_manager.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
