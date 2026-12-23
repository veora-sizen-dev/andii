---
name: migration-path-planner
description: Use when migrating Views->Compose, UIKit->SwiftUI, or RN old-arch->new-arch incrementally. Skill ID P-24-04 (Planning). Integrates with: Consumes legacy modules (android-views-legacy, ios-uikit-objc); feeds C-06 sdk-upgrade-migrator per slice.
---

# P-24-04 · migration-path-planner

## Purpose

Plan a UI-stack migration as dependency-ordered slices with exit tests and rollback points.

## Inputs / Outputs

**Inputs**
- `from_stack, to_stack, slices[{id,title,depends_on,exit_tests}]`

**Outputs**
- `migration-plan.md + migration-plan.json`

## Prerequisites

- Source stack identified; no build tooling

## Steps

1. Validate slice ids unique and dependencies known
2. Detect dependency cycles
3. Topologically order slices
4. Emit plan with per-slice exit tests and rollback note

Run it (from the package root):

```bash
python3 skills/planning/migration-path-planner/scripts/run.py --help
python3 skills/planning/migration-path-planner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Plan is acyclic, every slice has exit_tests, order respects dependencies.

## Failure modes

Cycle or unknown dependency -> BLOCKED. Slice without exit_tests -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes legacy modules (android-views-legacy, ios-uikit-objc); feeds C-06 sdk-upgrade-migrator per slice. Language/framework packs: languages/kotlin, languages/swift, languages/typescript (by source stack). Overlap check: C-06 upgrades versions; this migrates UI stacks in slices. No migration planner existed..

## Example

Views->Compose in 3 slices: design-system, first screen, full cutover, each with screenshot exit tests.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_migration_path_planner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
