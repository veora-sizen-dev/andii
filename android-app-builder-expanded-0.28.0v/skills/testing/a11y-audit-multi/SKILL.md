---
name: a11y-audit-multi
description: Use when auditing accessibility beyond Android (iOS VoiceOver, RN a11y props, Flutter semantics). Skill ID P-24-20 (Testing). Integrates with: Extends E1 Android a11y audit to iOS/RN/Flutter; feeds D-05/D-08 gates.
---

# P-24-20 · a11y-audit-multi

## Purpose

Audit cross-stack accessibility declarations (labels, traits/roles, semantics, focus order, contrast) and list violations.

## Inputs / Outputs

**Inputs**
- `screens[{name,stack,elements[{id,label,role,contrast_ratio,focusable}]}]`

**Outputs**
- `a11y-report.json`

## Prerequisites

- Screen inventories from any stack; no build tooling

## Steps

1. Validate screens/elements inventoried, stacks known
2. Flag elements missing labels
3. Flag contrast below 4.5:1
4. Flag interactive elements without roles

Run it (from the package root):

```bash
python3 skills/testing/a11y-audit-multi/scripts/run.py --help
python3 skills/testing/a11y-audit-multi/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with zero violations; every violation names screen and element.

## Failure modes

No screens -> BLOCKED. Unknown stack -> BLOCKED. Violations -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Extends E1 Android a11y audit to iOS/RN/Flutter; feeds D-05/D-08 gates. Language/framework packs: all language packs (declaration formats). Overlap check: E1 audit is Android-static; cross-stack a11y is new..

## Example

iOS screen with unlabeled button -> NEEDS_WORK [jobs-screen/book-btn: missing label].

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_a11y_audit_multi.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
