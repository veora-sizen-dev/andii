---
name: golden-snapshot-multi
description: Use when governing Flutter golden files and RN snapshots under one threshold policy. Skill ID P-24-19 (Testing). Integrates with: Extends D-05 snapshot-visual-regression to Flutter/RN; consumes P-24-08 tokens.
---

# P-24-19 · golden-snapshot-multi

## Purpose

Validate golden/snapshot baselines (Flutter matchGoldenFile, RN Jest snapshots) against D-05 thresholds and staleness rules.

## Inputs / Outputs

**Inputs**
- `baselines[{name,stack,updated_days_ago,pixel_diff_pct,threshold_pct}]`

**Outputs**
- `golden-report.json`

## Prerequisites

- Baselines produced by P-24-01/P-24-02 scaffolds or CI

## Steps

1. Validate baselines inventoried with stacks known
2. Flag pixel diffs above threshold
3. Flag stale baselines (>90 days)
4. Verdict from findings

Run it (from the package root):

```bash
python3 skills/testing/golden-snapshot-multi/scripts/run.py --help
python3 skills/testing/golden-snapshot-multi/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when no threshold breaches and no stale baselines.

## Failure modes

No baselines -> BLOCKED. Breaches/staleness -> NEEDS_WORK naming each file.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Extends D-05 snapshot-visual-regression to Flutter/RN; consumes P-24-08 tokens. Language/framework packs: languages/dart, languages/typescript. Overlap check: D-05 covers Compose/SwiftUI/Maestro; golden/RN snapshot governance is new..

## Example

jobs.png flutter diff 0.4% <= 1% fresh -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_golden_snapshot_multi.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
