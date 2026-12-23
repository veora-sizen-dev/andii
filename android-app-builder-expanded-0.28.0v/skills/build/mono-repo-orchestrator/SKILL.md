---
name: mono-repo-orchestrator
description: Use when building/testing a polyglot mono-repo (Gradle+SPM+pub+npm) as one DAG. Skill ID P-24-14 (Build). Integrates with: Executes the intent of F-03 locally; consumes B-05 module boundaries.
---

# P-24-14 · mono-repo-orchestrator

## Purpose

Validate a mono-repo module DAG across build tools and emit a topologically ordered execution plan.

## Inputs / Outputs

**Inputs**
- `modules[{name,tool,depends_on[]}]`

**Outputs**
- `orchestration-plan.json + orchestration-plan.md`

## Prerequisites

- Module inventory with tools and dependencies

## Steps

1. Validate module names unique and tools known
2. Check dependencies resolve
3. Detect cycles and topologically sort
4. Emit execution waves

Run it (from the package root):

```bash
python3 skills/build/mono-repo-orchestrator/scripts/run.py --help
python3 skills/build/mono-repo-orchestrator/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Plan is acyclic with deterministic wave ordering; unknown tools BLOCK.

## Failure modes

Cycle/unknown dependency -> BLOCKED. Module without tool -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Executes the intent of F-03 locally; consumes B-05 module boundaries. Language/framework packs: all language packs (by module tool). Overlap check: F-03 emits CI YAML; local DAG validation/execution planning is new..

## Example

modules app(gradle)->shared(kmp)->ui(compose) -> waves [[shared],[app]] ordering emitted.

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_mono_repo_orchestrator.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
