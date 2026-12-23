---
name: lint-format-gate
description: Use when enforcing Kotlin/Swift style and static checks locally or in CI. Skill ID D-06 (Testing & quality). Integrates with: E3 policy_lint.py/openapi_lint.py pattern; C-01/C-02 runners; F-03 CI.
---

# D-06 · lint-format-gate

## Purpose

Run detekt/ktlint/SwiftLint/SwiftFormat with auto-fix reporting, gated for CI.

## Inputs / Outputs

**Inputs**
- `project dir, tool config (rules JSON), --fix optional`

**Outputs**
- `lint-report.json (per-tool findings), verdict`

## Prerequisites

- Live tools optional; --dry-run emits exact commands; fixture mode lints sample files with built-in rules

## Steps

1. Detect project type (Gradle vs SPM)
2. Dry-run: emit commands. Fixture: apply built-in line-length/trailing-whitespace/tab rules to samples
3. Live: run tools if present; absent tool = labelled skip, never pass
4. Gate: errors>0 -> BLOCKED (or NEEDS_WORK with --warn-only)

Run it (from the package root):

```bash
python3 skills/testing/lint-format-gate/scripts/run.py --help
python3 skills/testing/lint-format-gate/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Findings enumerated per file/tool; absent tools explicitly 'skipped-unavailable'.

## Failure modes

Tool missing in live strict mode -> NEEDS_WORK. Parse error in config -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E3 policy_lint.py/openapi_lint.py pattern; C-01/C-02 runners; F-03 CI

## Example

Fixture Swift file with 121-char line -> 1 error (line-length); dry-run Gradle plan lists detekt+ktlint.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_lint_format_gate.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
