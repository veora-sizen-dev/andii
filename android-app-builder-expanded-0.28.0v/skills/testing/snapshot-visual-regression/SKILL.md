---
name: snapshot-visual-regression
description: Use when guarding visual regressions across Android and iOS screens. Skill ID D-05 (Testing & quality). Integrates with: E1 ch.10 + Threadline screenshots precedent; B-03/B-04 previews.
---

# D-05 · snapshot-visual-regression

## Purpose

Capture and compare UI screenshots (Compose/SwiftUI previews, Maestro flows) with thresholds.

## Inputs / Outputs

**Inputs**
- `manifest JSON: shots (platform, name, baseline path, threshold) + actual dir`

**Outputs**
- `visual-report.json (per-shot diff metric + verdict), updated baselines (--update)`

## Prerequisites

- Baseline images for live compare; fixture mode uses generated placeholder PNGs

## Steps

1. Verify baseline+actual exist per shot
2. Compare bytes/dimensions (stdlib PNG size check; pixel diff when PIL available, else byte-diff labelled)
3. Apply per-shot threshold; never silently update baselines
4. --update copies actuals to baselines with manifest record

Run it (from the package root):

```bash
python3 skills/testing/snapshot-visual-regression/scripts/run.py --help
python3 skills/testing/snapshot-visual-regression/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every shot verdicted; baseline updates only via explicit --update.

## Failure modes

Missing baseline -> BLOCKED 'no baseline' (not pass). Missing actual -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E1 ch.10 + Threadline screenshots precedent; B-03/B-04 previews

## Example

Manifest 2 shots: login-android identical bytes PASS; home-ios differs -> FAIL with size delta.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_snapshot_visual_regression.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
