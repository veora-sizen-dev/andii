---
name: backend-for-frontend-composer
description: Use when composing per-client-family BFF aggregation contracts over existing APIs. Skill ID P-24-11 (Architecture). Integrates with: Composes B-01 contracts per client; consumes E3 backend blueprints.
---

# P-24-11 · backend-for-frontend-composer

## Purpose

Compose backend-for-frontend contracts: each client family gets an aggregation spec over named backend APIs with its own error/field shaping.

## Inputs / Outputs

**Inputs**
- `apis[], clients[{name,aggregates[]}]`

**Outputs**
- `bff-contracts.json + bff-contracts.md`

## Prerequisites

- B-01 API contracts exist for the aggregated APIs

## Steps

1. Validate api catalog and clients
2. Check every aggregate references a known api
3. Emit per-client contracts with shaping rules
4. Record versioning per client

Run it (from the package root):

```bash
python3 skills/architecture/backend-for-frontend-composer/scripts/run.py --help
python3 skills/architecture/backend-for-frontend-composer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Unknown api references BLOCK; every client has >=1 aggregate.

## Failure modes

Client aggregating an unknown api -> BLOCKED naming it. Empty aggregates -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Composes B-01 contracts per client; consumes E3 backend blueprints. Language/framework packs: references/integration/consistency.md (API versioning). Overlap check: E3/B-01 design single APIs; per-client BFF composition is new..

## Example

apis[jobs,users], client 'tech-mobile' aggregates[jobs,users] -> BFF contract v1.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_backend_for_frontend_composer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
