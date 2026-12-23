---
name: roadmap-milestone-planner
description: Use when planning delivery phases, milestones, and exit criteria for a mobile+SaaS product. Skill ID A-03 (Planning & product definition). Integrates with: A-01, A-02; feeds D-08 coverage gates and F-06 rollout.
---

# A-03 · roadmap-milestone-planner

## Purpose

Emit a phased roadmap with milestone acceptance tests from a PRD and platform strategy.

## Inputs / Outputs

**Inputs**
- `prd.md / requirements.json, strategy.json (A-02)`

**Outputs**
- `roadmap.md, milestones.json (each milestone: scope, exit tests, dependencies)`

## Prerequisites

- A-01 and A-02 outputs preferred; brief.md accepted with warning

## Steps

1. Group stories into milestones by dependency and value
2. Attach exit acceptance tests per milestone (from A-01 criteria)
3. Order milestones so contracts precede clients, clients precede store lanes
4. Emit roadmap + milestones.json; validate acyclic dependencies

Run it (from the package root):

```bash
python3 skills/planning/roadmap-milestone-planner/scripts/run.py --help
python3 skills/planning/roadmap-milestone-planner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Milestones form a DAG; every milestone has >=1 exit test; no story left unassigned.

## Failure modes

Dependency cycle -> BLOCKED naming the cycle. Unassigned story -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: A-01, A-02; feeds D-08 coverage gates and F-06 rollout

## Example

M1 contracts+backend skeleton (exit: contract tests green), M2 Android MVP, M3 iOS parity, M4 store rollout.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_roadmap_milestone_planner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
