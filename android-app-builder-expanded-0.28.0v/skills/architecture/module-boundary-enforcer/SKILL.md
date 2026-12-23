---
name: module-boundary-enforcer
description: Use when checking that modules respect declared layering (e.g., features must not depend on app, shared must not import platform APIs). Skill ID B-05 (Architecture & contracts). Integrates with: B-02/B-03/B-04 manifests; E8 parity categories; E1 modular-gradle chapter.
---

# B-05 · module-boundary-enforcer

## Purpose

Verify dependency direction and architecture rules across Gradle, SPM, and KMP module graphs.

## Inputs / Outputs

**Inputs**
- `module graph JSON: modules with type + depends_on (or --scan a scaffolded tree)`

**Outputs**
- `boundary report (violations list), READY/NEEDS_WORK/BLOCKED`

## Prerequisites

- Module graph JSON; rules: shared->platform forbidden, feature->feature forbidden unless declared

## Steps

1. Load graph; detect cycles
2. Check direction rules per module type
3. Check platform leakage (shared importing android/ios modules)
4. Emit report with violating edges

Run it (from the package root):

```bash
python3 skills/architecture/module-boundary-enforcer/scripts/run.py --help
python3 skills/architecture/module-boundary-enforcer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

No cycles; no forbidden edges; report lists checked rules.

## Failure modes

Cycle or forbidden edge -> BLOCKED with edge path. Missing graph -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-02/B-03/B-04 manifests; E8 parity categories; E1 modular-gradle chapter

## Example

Graph with shared->androidApp edge -> BLOCKED: 'shared-core -> app (platform leakage)'.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_module_boundary_enforcer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
