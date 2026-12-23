---
name: gradle-build-runner
description: Use when compiling or testing an Android/KMP project and needing a machine-readable result. Skill ID C-01 (Build & code generation). Integrates with: E1 modular Gradle conventions; feeds C-04 packager, E9 evidence.
---

# C-01 · gradle-build-runner

## Purpose

Run Gradle builds/tests with structured logs, variant matrix, and failure triage.

## Inputs / Outputs

**Inputs**
- `project dir with gradlew, tasks list, variants`

**Outputs**
- `build-report.json (tasks, exit codes, duration, triage hints), console log tail`

## Prerequisites

- JDK + Gradle wrapper in target project for live mode; --dry-run needs neither

## Steps

1. Preflight: gradlew executable? java present? (live mode)
2. --dry-run: emit exact command plan without executing
3. Live: run each task, capture exit code + first failure signature
4. Triage: map known signatures (dependency resolution, Kotlin daemon, SDK license) to hints

Run it (from the package root):

```bash
python3 skills/build/gradle-build-runner/scripts/run.py --help
python3 skills/build/gradle-build-runner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Report per task with exit code; dry-run plan complete; failures triaged, never hidden.

## Failure modes

Preflight fail (live) -> BLOCKED 'unverified-live: <missing>'. Task failure -> BLOCKED with triage hint; exit code propagates.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E1 modular Gradle conventions; feeds C-04 packager, E9 evidence

## Example

--dry-run on Threadline: plan [':app:testDebugUnitTest', ':app:assembleDebug'] emitted; live without JDK -> BLOCKED unverified-live.

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_gradle_build_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
