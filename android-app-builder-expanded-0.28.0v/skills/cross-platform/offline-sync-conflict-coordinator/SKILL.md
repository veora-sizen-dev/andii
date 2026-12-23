---
name: offline-sync-conflict-coordinator
description: Use when offline-first behaviour must agree across Android, iOS, backend, and any hybrid shell. Skill ID H-04 (Cross-platform & hybrid coordination). Integrates with: B-06, E2 offline-sync + WorkManager, E4 outbox relay, E3 idempotency.
---

# H-04 · offline-sync-conflict-coordinator

## Purpose

Specify end-to-end offline sync: queues, retries, conflict resolution, and server reconciliation.

## Inputs / Outputs

**Inputs**
- `sync spec JSON (from B-06): entities, queue policy, conflict rules, server endpoint contract`

**Outputs**
- `sync-protocol.json (state machine, retry/backoff, tombstones), per-platform step tables`

## Prerequisites

- B-06 sync-policy.json required

## Steps

1. Validate conflict winner per entity + tombstone handling
2. Emit protocol: enqueue->persist->flush(idempotent)->ack->reconcile
3. Per-platform tables: WorkManager / BackgroundTasks / backend outbox relay
4. Failure modes: partial flush, clock skew, duplicate delivery (idempotency keys)

Run it (from the package root):

```bash
python3 skills/cross-platform/offline-sync-conflict-coordinator/scripts/run.py --help
python3 skills/cross-platform/offline-sync-conflict-coordinator/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Protocol complete per entity; idempotency required on flush; states exhaustive.

## Failure modes

Entity without conflict rule -> BLOCKED. Flush without idempotency key -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-06, E2 offline-sync + WorkManager, E4 outbox relay, E3 idempotency

## Example

Order entity LWW+tombstones -> protocol with 5 states, backoff 1s..60s, Idempotency-Key required.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_offline_sync_conflict_coordinator.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
