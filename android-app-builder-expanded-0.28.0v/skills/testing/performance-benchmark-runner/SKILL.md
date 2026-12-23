---
name: performance-benchmark-runner
description: Use when verifying startup/render performance budgets on Android or iOS. Skill ID D-07 (Testing & quality). Integrates with: E1 ch.09 performance + macrobenchmark guidance; C-01, D-02.
---

# D-07 · performance-benchmark-runner

## Purpose

Run Macrobenchmark/XCMeasure baselines and startup budgets, diffed against thresholds.

## Inputs / Outputs

**Inputs**
- `budget spec JSON: metric, platform, threshold; results dir or fixture`

**Outputs**
- `perf-report.json (measured vs budget, verdict)`

## Prerequisites

- Live: device/emulator + benchmark modules; fixture mode evaluates supplied metrics

## Steps

1. Load budgets; validate metric names per platform
2. Fixture: compare supplied metrics to budgets
3. Live: emit runner commands (C-01/D-02) and parse outputs when present
4. Gate regressions beyond threshold; report headroom

Run it (from the package root):

```bash
python3 skills/testing/performance-benchmark-runner/scripts/run.py --help
python3 skills/testing/performance-benchmark-runner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every budget verdicted with measured value + headroom; missing metric = BLOCKED not pass.

## Failure modes

Metric absent -> BLOCKED 'no measurement'. Live without device -> unverified-live.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E1 ch.09 performance + macrobenchmark guidance; C-01, D-02

## Example

Budget cold-start<=800ms; fixture 812ms -> FAIL (+12ms over).

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_performance_benchmark_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
