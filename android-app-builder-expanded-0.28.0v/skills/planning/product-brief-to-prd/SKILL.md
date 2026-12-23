---
name: product-brief-to-prd
description: Use when a request starts from an idea or brief and needs requirements before any design or code. Skill ID A-01 (Planning & product definition). Integrates with: B-02 platform-strategy-decider consumes requirements.json; E3 backend blueprints.
---

# A-01 · product-brief-to-prd

## Purpose

Turn a raw product brief into a PRD with user stories, acceptance criteria, and explicit non-goals.

## Inputs / Outputs

**Inputs**
- `brief.md or brief.json: problem, users, goals, constraints`

**Outputs**
- `prd.md (stories + acceptance criteria), requirements.json (machine-readable)`

## Prerequisites

- A brief text file; no build tooling required

## Steps

1. Parse brief into problem/users/goals/constraints
2. Draft user stories in As-a/I-want/So-that form
3. Attach measurable acceptance criteria (Given/When/Then) to each story
4. Record non-goals and assumptions explicitly
5. Emit prd.md + requirements.json and validate criteria coverage

Run it (from the package root):

```bash
python3 skills/planning/product-brief-to-prd/scripts/run.py --help
python3 skills/planning/product-brief-to-prd/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every story has >=1 measurable acceptance criterion; non-goals section present; JSON validates against the emitted schema keys.

## Failure modes

Brief missing users or goals -> BLOCKED with missing-field list. Vague criteria (no measurable verb) -> NEEDS_WORK naming the story.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-02 platform-strategy-decider consumes requirements.json; E3 backend blueprints

## Example

Input brief: 'offline-first field-service app for technicians'. Output: 6 stories, 14 criteria, non-goals incl. 'no customer-facing booking in v1'.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_product_brief_to_prd.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
