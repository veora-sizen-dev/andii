---
name: android-test-runner
description: Use when executing Android unit or Compose/Espresso instrumented tests with a gated result. Skill ID D-01 (Testing & quality). Integrates with: C-01 gradle-build-runner, E1 ch.10 testing; feeds A-04 traceability.
---

# D-01 · android-test-runner

## Purpose

Run JVM and instrumented Android tests and publish JUnit/coverage summaries.

## Inputs / Outputs

**Inputs**
- `project dir, test tasks, optional device/emulator spec`

**Outputs**
- `test-report.json (suites, counts, failures), junit/ dir copy`

## Prerequisites

- Live: JDK+Gradle (+device for instrumented); --dry-run needs neither

## Steps

1. Preflight per tier (jvm vs instrumented)
2. --dry-run emits task plan
3. Live: run, parse JUnit XML, count pass/fail/skip
4. Gate: any failure -> BLOCKED with failing suite names

Run it (from the package root):

```bash
python3 skills/testing/android-test-runner/scripts/run.py --help
python3 skills/testing/android-test-runner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Counts reconcile with JUnit XML; verdict correct; dry-run labelled.

## Failure modes

No toolchain (live) -> BLOCKED unverified-live. XML missing after run -> BLOCKED 'no evidence'.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: C-01 gradle-build-runner, E1 ch.10 testing; feeds A-04 traceability

## Example

Dry-run: plan [testDebugUnitTest, connectedDebugAndroidTest]; fixture XML with 1 failure -> BLOCKED naming suite.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_android_test_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
