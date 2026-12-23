---
name: ios-test-runner
description: Use when executing iOS tests on a Mac/simulator with a gated machine-readable result. Skill ID D-02 (Testing & quality). Integrates with: C-02 xcode-build-runner, B-03 test stubs; feeds A-04.
---

# D-02 · ios-test-runner

## Purpose

Run XCTest/XCUITest and Swift Testing suites and publish result summaries.

## Inputs / Outputs

**Inputs**
- `package/project dir, scheme, destination simulator`

**Outputs**
- `test-report.json (suites, counts, failures), xcresult summary note`

## Prerequisites

- Live: macOS+Xcode+simulator; --dry-run anywhere

## Steps

1. Preflight xcodebuild/swift (live)
2. --dry-run emits plan
3. Live: run swift test / xcodebuild test; parse output counts
4. Gate on failures; label simulator vs device evidence distinctly

Run it (from the package root):

```bash
python3 skills/testing/ios-test-runner/scripts/run.py --help
python3 skills/testing/ios-test-runner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Counts reported; simulator evidence never labelled device evidence.

## Failure modes

Linux sandbox live -> BLOCKED unverified-live (expected). Parse failure -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: C-02 xcode-build-runner, B-03 test stubs; feeds A-04

## Example

Dry-run on B-03 package: plan ['swift test']; fixture log with 2 failures -> BLOCKED.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_ios_test_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
