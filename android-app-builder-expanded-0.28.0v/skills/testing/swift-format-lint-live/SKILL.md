---
name: swift-format-lint-live
description: Use when running SwiftLint/SwiftFormat live behind the D-06 gate on macOS. Skill ID P-24-15 (Testing). Integrates with: Live execution arm of D-06 lint-format-gate for Swift.
---

# P-24-15 · swift-format-lint-live

## Purpose

Run SwiftLint/SwiftFormat for real (preflight + execution) behind the lint gate; dry-run emits the plan.

## Inputs / Outputs

**Inputs**
- `tasks[] (lint|format), project_dir`

**Outputs**
- `build-plan.json (dry-run) / build-report.json (live)`

## Prerequisites

- swiftlint/swiftformat binaries for live runs (macOS/Linux); dry-run needs nothing

## Steps

1. Map tasks to swiftlint/swiftformat commands
2. Dry-run: emit plan only
3. Live: preflight binaries, then execute
4. Report per-command exit codes

Run it (from the package root):

```bash
python3 skills/testing/swift-format-lint-live/scripts/run.py --help
python3 skills/testing/swift-format-lint-live/scripts/run.py <input.json> --output-dir <out-dir> --dry-run
```

## Success criteria

Dry-run READY with plan; live missing binaries -> BLOCKED unverified-live (never a pass).

## Failure modes

Unknown task -> BLOCKED. Missing swiftlint -> BLOCKED unverified-live.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Live execution arm of D-06 lint-format-gate for Swift. Language/framework packs: languages/swift. Overlap check: D-06 had fixture rules for Swift; live tool execution is new..

## Example

--dry-run tasks[lint] -> READY plan (swiftlint lint).

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_swift_format_lint_live.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
