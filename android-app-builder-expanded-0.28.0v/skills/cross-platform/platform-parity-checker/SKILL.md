---
name: platform-parity-checker
description: Use when auditing that declared parity (E8 categories) matches implemented capabilities. Skill ID H-01 (Cross-platform & hybrid coordination). Integrates with: E8 hybrid-mobile parity categories, B-02/B-03/B-04 manifests, D-04 vectors.
---

# H-01 · platform-parity-checker

## Purpose

Diff feature and behaviour parity across Android, iOS, backend, and hybrid-web; emit gap report.

## Inputs / Outputs

**Inputs**
- `parity matrix JSON: capabilities x platforms (implemented/partial/absent/na), manifests from B-02/B-03/B-04`

**Outputs**
- `parity-report.json (gaps by severity), verdict`

## Prerequisites

- Matrix or manifests; 'na' requires rationale field

## Steps

1. Load matrix+manifests; merge with manifest precedence noted
2. Check: declared-shared must be implemented everywhere claimed
3. Check: platform-only must carry rationale
4. Report gaps: missing-shared=HIGH, undocumented-divergence=MEDIUM

Run it (from the package root):

```bash
python3 skills/cross-platform/platform-parity-checker/scripts/run.py --help
python3 skills/cross-platform/platform-parity-checker/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every capability verdicted per platform; verdict follows gap severities.

## Failure modes

Shared claimed but absent on a platform -> BLOCKED. 'na' without rationale -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E8 hybrid-mobile parity categories, B-02/B-03/B-04 manifests, D-04 vectors

## Example

Matrix: checkout ios=absent(shared) -> HIGH gap, BLOCKED with capability name.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_platform_parity_checker.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
