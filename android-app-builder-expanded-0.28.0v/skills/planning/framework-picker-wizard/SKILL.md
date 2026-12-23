---
name: framework-picker-wizard
description: Use when choosing a whole framework (not a single feature) from the 9-row compatibility matrix. Skill ID P-24-03 (Planning). Integrates with: Deepens A-02 platform-strategy-decider from per-feature to whole-framework scoring; consumes compatibility-matrix.json.
---

# P-24-03 · framework-picker-wizard

## Purpose

Score whole frameworks against weighted criteria (team skills, UI fidelity, sharing target, performance, native access, time-to-market, maintenance) and emit an ADR.

## Inputs / Outputs

**Inputs**
- `criteria[{name,weight,scores{framework:0-5}}]`

**Outputs**
- `adr-framework-choice.md + framework-scores.json`

## Prerequisites

- references/integration/decision-matrix.md read; no build tooling

## Steps

1. Validate >=2 frameworks scored and weights > 0
2. Compute weighted totals
3. Rank frameworks and record runner-up
4. Emit ADR with reversal conditions

Run it (from the package root):

```bash
python3 skills/planning/framework-picker-wizard/scripts/run.py --help
python3 skills/planning/framework-picker-wizard/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Winner and runner-up named with weighted scores; criteria without scores BLOCK.

## Failure modes

Single-framework input or zero weights -> NEEDS_WORK naming the criterion.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Deepens A-02 platform-strategy-decider from per-feature to whole-framework scoring; consumes compatibility-matrix.json. Language/framework packs: references/integration (all packs referenced, none required locally). Overlap check: A-02 scores features with native escape hatches; this scores entire stacks incl. deferred tiers..

## Example

Criteria team-skills=3, performance=2 -> Flutter 4.1 beats RN 3.4 (illustrative).

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_framework_picker_wizard.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
