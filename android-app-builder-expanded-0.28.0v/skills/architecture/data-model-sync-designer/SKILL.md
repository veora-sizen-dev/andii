---
name: data-model-sync-designer
description: Use when defining persistent data models that must agree across mobile local stores and the SaaS backend. Skill ID B-06 (Architecture & contracts). Integrates with: E2 offline-sync.md, E3 ch.06/ch.15, E4 migrations; feeds H-04.
---

# B-06 · data-model-sync-designer

## Purpose

Design Room/Core Data/Postgres schemas plus one sync/conflict policy as a single contract set.

## Inputs / Outputs

**Inputs**
- `entity spec JSON: entities, fields, tenancy, sync needs`

**Outputs**
- `schemas/room.json, schemas/coredata.json, schemas/postgres.sql, sync-policy.json`

## Prerequisites

- Entity spec with tenant scoping decision

## Steps

1. Validate: tenant-scoped entities declare tenant_id everywhere
2. Emit three schema dialects from one entity spec
3. Emit sync policy: queue, retry, conflict winner, tombstones
4. Cross-check field parity across dialects

Run it (from the package root):

```bash
python3 skills/architecture/data-model-sync-designer/scripts/run.py --help
python3 skills/architecture/data-model-sync-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

All dialects emitted; field sets identical; sync policy complete.

## Failure modes

Field mismatch across dialects -> BLOCKED. Missing tenant_id on scoped entity -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E2 offline-sync.md, E3 ch.06/ch.15, E4 migrations; feeds H-04

## Example

Entity Order(id, tenant_id, updated_at, deleted_at) -> 3 schemas + last-write-wins-with-tombstones policy.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_data_model_sync_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
