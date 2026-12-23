---
name: api-contract-first-designer
description: Use when defining or reviewing mobile-backend APIs before implementation. Skill ID B-01 (Architecture & contracts). Integrates with: E3 scripts/backend/openapi_lint.py + policy_lint.py; E3 ch.03/ch.11; feeds C-03, D-03.
---

# B-01 · api-contract-first-designer

## Purpose

Design versioned OpenAPI/GraphQL contracts with a standard error envelope, linted before code.

## Inputs / Outputs

**Inputs**
- `contract spec JSON: resources, operations, auth, version`

**Outputs**
- `openapi.yaml (or graphql SDL), contract.json manifest, lint report`

## Prerequisites

- Python 3 stdlib only for offline mode; E3 openapi_lint.py available in package

## Steps

1. Validate spec: every operation has id, auth, error responses
2. Emit OpenAPI 3.1 skeleton with RFC9457 error envelope and idempotency headers
3. Run lint rules (naming, versioning, pagination, tenant scoping)
4. Hand off to C-03 for client generation and D-03 for contract tests

Run it (from the package root):

```bash
python3 skills/architecture/api-contract-first-designer/scripts/run.py --help
python3 skills/architecture/api-contract-first-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Lint passes; every operation declares auth + errors + version; manifest emitted.

## Failure modes

Missing auth on mutating op -> BLOCKED. Naming violations -> NEEDS_WORK with locations.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E3 scripts/backend/openapi_lint.py + policy_lint.py; E3 ch.03/ch.11; feeds C-03, D-03

## Example

Spec for /orders -> openapi.yaml with POST /orders (Idempotency-Key required), GET list with cursor pagination.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_api_contract_first_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
