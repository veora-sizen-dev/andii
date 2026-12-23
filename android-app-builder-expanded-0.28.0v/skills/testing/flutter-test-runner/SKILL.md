---
name: flutter-test-runner
description: Use when running Flutter unit/widget/integration tests with structured summaries. Skill ID P-24-17 (Testing). Integrates with: Testing arm over P-24-12 flutter-build-runner; feeds D-08 coverage gate.
---

# P-24-17 · flutter-test-runner

## Purpose

Run flutter test / integration_test tasks with structured summaries; dry-run emits the plan.

## Inputs / Outputs

**Inputs**
- `tasks[] (test|integration), project_dir`

**Outputs**
- `build-plan.json (dry-run) / build-report.json (live)`

## Prerequisites

- Flutter SDK for live runs; dry-run needs nothing

## Steps

1. Map tasks to flutter test commands
2. Dry-run: emit plan only
3. Live: preflight flutter, then execute
4. Report per-command exit codes

Run it (from the package root):

```bash
python3 skills/testing/flutter-test-runner/scripts/run.py --help
python3 skills/testing/flutter-test-runner/scripts/run.py <input.json> --output-dir <out-dir> --dry-run
```

## Success criteria

Dry-run READY with plan; live missing flutter -> BLOCKED unverified-live.

## Failure modes

Unknown task -> BLOCKED. Missing flutter -> BLOCKED unverified-live.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Testing arm over P-24-12 flutter-build-runner; feeds D-08 coverage gate. Language/framework packs: languages/dart. Overlap check: D-01/D-02 are Android/iOS only; Flutter test execution is new..

## Example

--dry-run tasks[test] -> READY plan (flutter test).

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_flutter_test_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
