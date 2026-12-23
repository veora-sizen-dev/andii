---
name: estimation-scope-cutter
description: Use when scoping an MVP, negotiating cuts, or producing effort bands for a roadmap. Skill ID A-06 (Planning & product definition). Integrates with: A-01, A-03.
---

# A-06 · estimation-scope-cutter

## Purpose

Estimate effort bands per story and cut a shippable MVP scope with explicit deferrals.

## Inputs / Outputs

**Inputs**
- `requirements.json with story points/effort hints, capacity profile`

**Outputs**
- `estimate.json (bands per story/milestone), mvp-scope.md (in/out/deferred)`

## Prerequisites

- A-01 requirements; capacity optional (defaults stated)

## Steps

1. Assign T-shirt sizes where missing, with rationale
2. Sum bands per milestone; show range not point estimate
3. Cut lowest value-density stories until MVP fits capacity
4. Emit in/out/deferred lists; deferred items keep their estimates

Run it (from the package root):

```bash
python3 skills/planning/estimation-scope-cutter/scripts/run.py --help
python3 skills/planning/estimation-scope-cutter/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

MVP fits stated capacity; every story classified in/out/deferred; bands shown as ranges.

## Failure modes

No capacity and no stories -> BLOCKED. MVP cannot fit even minimum scope -> NEEDS_WORK with smallest shippable set.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: A-01, A-03

## Example

Capacity 6 weeks: M1+M2 stories in, reporting deferred to M3 with band 2-3 weeks.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_estimation_scope_cutter.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
