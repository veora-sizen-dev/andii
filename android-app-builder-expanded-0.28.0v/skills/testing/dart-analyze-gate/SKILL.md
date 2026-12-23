---
name: dart-analyze-gate
description: Use when gating Flutter/Dart code with dart analyze and format inside D-06/D-08. Skill ID P-24-16 (Testing). Integrates with: Live Dart arm of D-06 lint-format-gate and D-08 coverage-quality-gate; complements P-24-15 for Swift.
---

# P-24-16 · dart-analyze-gate

## Purpose

Run dart analyze/format as a gated check; dry-run emits the plan, live preflights the Dart SDK.

## Inputs / Outputs

**Inputs**
- `tasks[] (analyze|format), project_dir`

**Outputs**
- `build-plan.json (dry-run) / build-report.json (live)`

## Prerequisites

- Dart SDK for live runs; dry-run needs nothing

## Steps

1. Map tasks to dart commands
2. Dry-run: emit plan only
3. Live: preflight dart on PATH, then execute
4. Report per-command exit codes

Run it (from the package root):

```bash
python3 skills/testing/dart-analyze-gate/scripts/run.py --help
python3 skills/testing/dart-analyze-gate/scripts/run.py <input.json> --output-dir <out-dir> --dry-run
```

## Success criteria

Dry-run READY with plan; live missing dart -> BLOCKED unverified-live (never a pass).

## Failure modes

Unknown task -> BLOCKED. Missing dart binary -> BLOCKED unverified-live.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Live Dart arm of D-06 lint-format-gate and D-08 coverage-quality-gate; complements P-24-15 for Swift. Language/framework packs: languages/dart. Overlap check: D-06 fixture rules existed for Android/Swift; live Dart execution is new..

## Example

--dry-run tasks[analyze] -> READY plan (dart analyze).

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_dart_analyze_gate.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
