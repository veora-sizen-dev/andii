---
name: hybrid-framework-decision-recorder
description: Use when recording a justified KMP vs Flutter vs React Native decision with bridges. Skill ID X-08 (Planning). Integrates with: Records the outcome of P-24-03 for hybrid specifically; bridges audited by P-24-10.
---

# X-08 · hybrid-framework-decision-recorder

## Purpose

Record a hybrid-framework decision as an ADR: chosen stack, rejected alternatives with scores, native-bridge inventory, and revisit triggers.

## Inputs / Outputs

**Inputs**
- `decision{chosen,alternatives[{name,score_0_5,reason}]}, bridges[{name,kind,owner}], revisit_triggers[]`

**Outputs**
- `adr-hybrid-decision.md + hybrid-decision.json`

## Prerequisites

- P-24-03 framework-picker scores available; references/hybrid/README.md read

## Steps

1. Validate chosen stack is one of kmp|flutter|react-native (+deferred noted)
2. Require >=2 alternatives with reasons
3. Inventory bridges with owners
4. Emit ADR with revisit triggers

Run it (from the package root):

```bash
python3 skills/planning/hybrid-framework-decision-recorder/scripts/run.py --help
python3 skills/planning/hybrid-framework-decision-recorder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with justified choice, scored alternatives, owned bridges.

## Failure modes

Choice without alternatives -> BLOCKED. Bridge without owner -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Records the outcome of P-24-03 for hybrid specifically; bridges audited by P-24-10. Language/framework packs: languages/kotlin, languages/dart, languages/typescript. Overlap check: P-24-03 scores; the hybrid ADR + bridge ownership record is new.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

Chosen flutter, alternatives[kmp 3 (team), rn 4 (perf)], bridges[payments owner=mobile] -> READY ADR.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_hybrid_framework_decision_recorder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/hybrid/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
