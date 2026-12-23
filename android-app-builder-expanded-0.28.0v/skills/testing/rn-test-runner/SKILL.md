---
name: rn-test-runner
description: Use when running React Native Jest/RNTL and E2E (Detox/Maestro) suites with summaries. Skill ID P-24-18 (Testing). Integrates with: Testing arm over P-24-13 rn-build-runner; feeds D-08 coverage gate.
---

# P-24-18 · rn-test-runner

## Purpose

Run RN test tasks (jest, detox, maestro) with structured summaries; dry-run emits the plan.

## Inputs / Outputs

**Inputs**
- `tasks[] (test|e2e), project_dir`

**Outputs**
- `build-plan.json (dry-run) / build-report.json (live)`

## Prerequisites

- Node/npm for live runs; dry-run needs nothing

## Steps

1. Map tasks to npm/npx commands (argument lists only)
2. Dry-run: emit plan only
3. Live: preflight node/npm, then execute
4. Report per-command exit codes

Run it (from the package root):

```bash
python3 skills/testing/rn-test-runner/scripts/run.py --help
python3 skills/testing/rn-test-runner/scripts/run.py <input.json> --output-dir <out-dir> --dry-run
```

## Success criteria

Dry-run READY with plan; live missing Node -> BLOCKED unverified-live.

## Failure modes

Unknown task -> BLOCKED. Missing node/npm -> BLOCKED unverified-live.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Testing arm over P-24-13 rn-build-runner; feeds D-08 coverage gate. Language/framework packs: languages/typescript. Overlap check: No RN test execution existed in 0.23-0.25..

## Example

--dry-run tasks[test,e2e] -> READY plan (npm test, npx detox test).

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_rn_test_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
