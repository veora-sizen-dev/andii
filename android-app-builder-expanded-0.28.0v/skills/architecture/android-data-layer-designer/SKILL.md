---
name: android-data-layer-designer
description: Use when designing the Android data layer (Room, DataStore, WorkManager, repositories). Skill ID X-02 (Architecture). Integrates with: Deepens B-06 data-model-sync-designer with the concrete Android store/job stack; sync policy consumed by H-04.
---

# X-02 · android-data-layer-designer

## Purpose

Design the offline-first data layer: Room schemas, DataStore preferences/proto, WorkManager jobs, and repository contracts with sync hooks.

## Inputs / Outputs

**Inputs**
- `entities[{name,fields[]}], stores[{name,kind(room|datastore-preferences|datastore-proto)}], jobs[{name,period,network_required}]`

**Outputs**
- `data-layer.json + data-layer.md`

## Prerequisites

- Feature list from A-01 PRD; references/android/README.md read

## Steps

1. Validate entities/stores/jobs
2. Require every entity a primary key field
3. Flag jobs needing network without constraint declared
4. Emit layer plan with migration/versioning notes

Run it (from the package root):

```bash
python3 skills/architecture/android-data-layer-designer/scripts/run.py --help
python3 skills/architecture/android-data-layer-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when entities keyed, stores typed, jobs constrained.

## Failure modes

Entity without primary key -> BLOCKED. Unconstrained network job -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Deepens B-06 data-model-sync-designer with the concrete Android store/job stack; sync policy consumed by H-04. Language/framework packs: languages/kotlin. Overlap check: B-06 designs schemas abstractly (Room mentioned 3x); concrete Room/DataStore/WorkManager design is new.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

entities[Job(id,title)], jobs[SyncJobs periodic+network] -> READY data-layer plan.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_android_data_layer_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/android/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
