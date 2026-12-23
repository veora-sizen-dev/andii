---
name: xcode-build-runner
description: Use when compiling or testing an iOS/KMP project on a Mac and needing a machine-readable result. Skill ID C-02 (Build & code generation). Integrates with: B-03 SPM packages; E9 iOS evidence categories; feeds C-04.
---

# C-02 · xcode-build-runner

## Purpose

Run Xcode/SPM builds and tests with the same structured reporting as the Gradle runner.

## Inputs / Outputs

**Inputs**
- `project dir (Package.swift or .xcodeproj), scheme, destination`

**Outputs**
- `build-report.json (xcodebuild/swift steps, exit codes, triage), log tail`

## Prerequisites

- macOS + Xcode for live mode; --dry-run works anywhere (incl. Linux sandbox)

## Steps

1. Preflight: xcodebuild present? (live mode)
2. --dry-run: emit xcodebuild/swift plan
3. Live: run build-for-testing + test-without-building where applicable
4. Triage: signing, simulator, SPM resolution signatures

Run it (from the package root):

```bash
python3 skills/build/xcode-build-runner/scripts/run.py --help
python3 skills/build/xcode-build-runner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Per-step exit codes reported; dry-run plan complete; live absences labelled unverified-live.

## Failure modes

No xcodebuild in live mode -> BLOCKED unverified-live (expected on Linux). Never claims a build passed unrun.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-03 SPM packages; E9 iOS evidence categories; feeds C-04

## Example

Dry-run on B-03 scaffold: plan ['swift build', 'swift test'] emitted with scheme/destination defaults.

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_xcode_build_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
