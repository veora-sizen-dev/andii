---
name: rn-build-runner
description: Use when building/testing a React Native app (Metro/Jest/tsc/native) with structured reports. Skill ID P-24-13 (Build). Integrates with: RN counterpart of C-01/C-02; feeds P-24-18 test runner and P-24-28 EAS lanes.
---

# P-24-13 · rn-build-runner

## Purpose

Run RN tasks (jest, typecheck, native builds) with structured reports; dry-run emits the plan.

## Inputs / Outputs

**Inputs**
- `tasks[] (test|typecheck), project_dir`

**Outputs**
- `build-plan.json (dry-run) / build-report.json (live)`

## Prerequisites

- Node/npm for live runs; dry-run needs nothing

## Steps

1. Map tasks to npm/npx commands (argument lists, never shell strings)
2. Dry-run: emit plan only
3. Live: preflight node/npm, then execute
4. Report per-command exit codes

Run it (from the package root):

```bash
python3 skills/build/rn-build-runner/scripts/run.py --help
python3 skills/build/rn-build-runner/scripts/run.py <input.json> --output-dir <out-dir> --dry-run
```

## Success criteria

Dry-run READY with full plan; live missing Node -> BLOCKED unverified-live.

## Failure modes

Unknown task -> BLOCKED. Missing node/npm -> BLOCKED unverified-live.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

RN counterpart of C-01/C-02; feeds P-24-18 test runner and P-24-28 EAS lanes. Language/framework packs: languages/typescript. Overlap check: No RN runner existed in 0.23/0.24..

## Example

--dry-run tasks[test,typecheck] -> READY plan (npm test, npx tsc --noEmit).

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_rn_build_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
