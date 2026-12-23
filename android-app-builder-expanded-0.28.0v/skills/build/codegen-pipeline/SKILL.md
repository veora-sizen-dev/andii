---
name: codegen-pipeline
description: Use when contracts change and clients/schemas must be regenerated consistently. Skill ID C-03 (Build & code generation). Integrates with: B-01, B-06, E3 openapi contracts; feeds D-03.
---

# C-03 · codegen-pipeline

## Purpose

Regenerate Room schemas, API clients (Kotlin/Swift), and protobuf stubs from contracts.

## Inputs / Outputs

**Inputs**
- `contract manifest (B-01), data-model output (B-06), output dir`

**Outputs**
- `generated/ tree (Kotlin client, Swift client, schema notes), generation manifest with hashes`

## Prerequisites

- B-01 contract.json and/or B-06 schemas present

## Steps

1. Hash inputs; refuse stale/missing contracts
2. Generate Kotlin + Swift client skeletons (types, endpoints, errors)
3. Emit Room schema descriptor from B-06 room.json
4. Manifest records input hashes so drift is detectable

Run it (from the package root):

```bash
python3 skills/build/codegen-pipeline/scripts/run.py --help
python3 skills/build/codegen-pipeline/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Outputs generated for every operation/entity; manifest hashes match inputs.

## Failure modes

Missing contract -> BLOCKED. Hash drift on re-run without --force -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-01, B-06, E3 openapi contracts; feeds D-03

## Example

orders contract (4 ops) -> OrdersApi.kt, OrdersApi.swift, room schema note; manifest hashes recorded.

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_codegen_pipeline.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
