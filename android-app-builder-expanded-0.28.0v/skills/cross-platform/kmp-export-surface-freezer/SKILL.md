---
name: kmp-export-surface-freezer
description: Use when freezing the Kotlin/Native API surface consumed by SwiftUI/Compose. Skill ID P-24-07 (Cross-platform). Integrates with: Consumes B-02 kmp-shared-module-scaffolder; audited later by P-24-10.
---

# P-24-07 · kmp-export-surface-freezer

## Purpose

Freeze and version the KMP exported API surface so native consumers get a stable, diffable contract.

## Inputs / Outputs

**Inputs**
- `module, exports[{symbol,version,signature}]`

**Outputs**
- `export-surface.json + export-surface.md`

## Prerequisites

- KMP module exists or is planned; B-02 scaffolder output preferred

## Steps

1. Validate symbols unique
2. Assign/verify version per symbol
3. Emit frozen surface with signature hashes
4. Flag breaking signature changes vs a previous surface if supplied

Run it (from the package root):

```bash
python3 skills/cross-platform/kmp-export-surface-freezer/scripts/run.py --help
python3 skills/cross-platform/kmp-export-surface-freezer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Surface is immutable once frozen; duplicates BLOCK; breaking changes flagged NEEDS_WORK.

## Failure modes

Duplicate symbol -> BLOCKED. Missing signature -> BLOCKED naming the symbol.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes B-02 kmp-shared-module-scaffolder; audited later by P-24-10. Language/framework packs: languages/kotlin. Overlap check: B-02 scaffolds the module; lifecycle governance of its exports is new..

## Example

Module 'shared' exports getJobs():List<Job> v1 -> frozen surface with hash.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_kmp_export_surface_freezer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
