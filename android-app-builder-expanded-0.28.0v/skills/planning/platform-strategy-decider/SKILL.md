---
name: platform-strategy-decider
description: Use when choosing Android/iOS/shared/hybrid technology boundaries for a product or feature. Skill ID A-02 (Planning & product definition). Integrates with: E8 hybrid-mobile architecture + compatibility-matrix.json; feeds B-02/B-03/H-03.
---

# A-02 · platform-strategy-decider

## Purpose

Recommend native/KMP/hybrid-web/shared-UI per feature with a scored, recorded ADR.

## Inputs / Outputs

**Inputs**
- `requirements.json (from A-01), team-skills profile, target platforms`

**Outputs**
- `ADR markdown with per-feature scores and decision, strategy.json`

## Prerequisites

- requirements.json or brief.md

## Steps

1. Score options (native-both, KMP-shared, CMP-shared-UI, hybrid-web-shell) per feature
2. Weight by team skills, performance needs, time-to-market, store constraints
3. Emit ADR with winner, runner-up, and reversal conditions
4. Flag features that must stay native (health, biometrics, background execution)

Run it (from the package root):

```bash
python3 skills/planning/platform-strategy-decider/scripts/run.py --help
python3 skills/planning/platform-strategy-decider/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

ADR exists with scores for >=2 options per feature and explicit native-escape-hatch list.

## Failure modes

Single-option input -> NEEDS_WORK. Missing platform targets -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E8 hybrid-mobile architecture + compatibility-matrix.json; feeds B-02/B-03/H-03

## Example

Input: 3 features. Output: reporting=KMP-shared, camera=native-both, marketing-pages=hybrid-web, with scores 8.1/6.4/5.9.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_platform_strategy_decider.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
