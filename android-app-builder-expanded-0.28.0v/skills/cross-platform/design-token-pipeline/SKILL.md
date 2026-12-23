---
name: design-token-pipeline
description: Use when exporting one design-token source to every client stack without drift. Skill ID P-24-08 (Cross-platform). Integrates with: Consumes E1 generate_theme / D-05 baselines; feeds P-24-19 golden snapshots.
---

# P-24-08 · design-token-pipeline

## Purpose

Export a single token source (colors, spacing, typography) to Android/iOS/Flutter/RN formats and report drift against a previous export.

## Inputs / Outputs

**Inputs**
- `tokens{color{},spacing{},typography{}}, previous{} (optional)`

**Outputs**
- `design-tokens.json + tokens.md (+ per-target JSON in report)`

## Prerequisites

- E1 UI-UX pack tokens or equivalent source exists

## Steps

1. Validate color and spacing groups present
2. Flatten to dotted paths
3. Diff against previous export if supplied
4. Emit canonical JSON + per-target projections

Run it (from the package root):

```bash
python3 skills/cross-platform/design-token-pipeline/scripts/run.py --help
python3 skills/cross-platform/design-token-pipeline/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Drift entries enumerated; missing core groups BLOCK.

## Failure modes

Empty tokens -> BLOCKED. Drift vs previous -> NEEDS_WORK listing changed paths (unless input accepts drift).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes E1 generate_theme / D-05 baselines; feeds P-24-19 golden snapshots. Language/framework packs: all language packs (format projections only). Overlap check: E1 generates Android tokens; cross-stack export + drift detection is new..

## Example

color.brand=#0B5FFF, spacing.md=16 -> tokens-android.json/ios/flutter/rn projections identical values.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_design_token_pipeline.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
