---
name: flutter-build-runner
description: Use when building/testing a Flutter app with structured, gated reports. Skill ID P-24-12 (Build). Integrates with: Flutter counterpart of C-01/C-02 runners; feeds P-24-17 test runner and P-24-27 release lanes.
---

# P-24-12 · flutter-build-runner

## Purpose

Run flutter analyze/test/build tasks with structured reports; dry-run emits the plan, live runs preflight the Flutter SDK.

## Inputs / Outputs

**Inputs**
- `tasks[] (test|analyze|build), project_dir`

**Outputs**
- `build-plan.json (dry-run) / build-report.json (live)`

## Prerequisites

- Flutter SDK for live runs; dry-run needs nothing

## Steps

1. Map tasks to flutter commands
2. Dry-run: emit plan only
3. Live: preflight flutter on PATH, then execute with timeout
4. Report per-command exit codes

Run it (from the package root):

```bash
python3 skills/build/flutter-build-runner/scripts/run.py --help
python3 skills/build/flutter-build-runner/scripts/run.py <input.json> --output-dir <out-dir> --dry-run
```

## Success criteria

Dry-run READY with full plan; live missing SDK -> BLOCKED unverified-live (never a pass).

## Failure modes

Unknown task -> BLOCKED. Missing flutter binary -> BLOCKED unverified-live.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Flutter counterpart of C-01/C-02 runners; feeds P-24-17 test runner and P-24-27 release lanes. Language/framework packs: languages/dart. Overlap check: C-01/C-02 cover Gradle/Xcode only; Flutter execution is new..

## Example

--dry-run tasks[test,analyze] -> READY plan with 2 commands.

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_flutter_build_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
