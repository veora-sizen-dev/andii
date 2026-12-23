---
name: ci-pipeline-builder
description: Use when setting up CI for Android/iOS/backend projects following this package's gates. Skill ID F-03 (Deployment & release). Integrates with: E9/E10/E11 gates, C-01/C-02, D-01/D-02/D-06/D-08, F-01.
---

# F-03 · ci-pipeline-builder

## Purpose

Emit GitHub Actions workflows wiring build, test, lint, evidence gates, and manual release.

## Inputs / Outputs

**Inputs**
- `pipeline spec JSON: platforms, gates enabled, triggers`

**Outputs**
- `.github/workflows/*.yml (ci, release-evidence, nightly), pipeline manifest`

## Prerequisites

- Gate scripts referenced by package-relative paths; secrets by env name only

## Steps

1. Validate spec gates exist as skills (C-01,D-01,D-06,E9...)
2. Emit ci.yml (build+test+lint), evidence.yml (E9/E10/E11 checks), release.yml (manual dispatch -> F-01 dry-run)
3. Pin actions by major version with comment to pin SHA for prod
4. Manifest lists job DAG

Run it (from the package root):

```bash
python3 skills/deployment/ci-pipeline-builder/scripts/run.py --help
python3 skills/deployment/ci-pipeline-builder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Workflows parse as YAML text with expected jobs; no secret values; DAG acyclic.

## Failure modes

Unknown gate name -> BLOCKED. Secret value detected -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E9/E10/E11 gates, C-01/C-02, D-01/D-02/D-06/D-08, F-01

## Example

Spec android+ios+backend -> 3 workflows; evidence job runs release_evidence_gate.py check.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_ci_pipeline_builder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
