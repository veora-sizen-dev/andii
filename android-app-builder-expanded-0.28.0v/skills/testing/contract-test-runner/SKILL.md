---
name: contract-test-runner
description: Use when verifying that Android/iOS clients and backend still agree on the API contract. Skill ID D-03 (Testing & quality). Integrates with: B-01 designer, C-03 codegen, E3 openapi_lint; E14 fixtures/agent-saas precedent.
---

# D-03 · contract-test-runner

## Purpose

Execute OpenAPI/pact-style contract tests between mobile clients and the SaaS backend.

## Inputs / Outputs

**Inputs**
- `contract manifest (B-01/C-03), provider base URL or fixture mode, consumer specs`

**Outputs**
- `contract-report.json (per-operation pass/fail, drift list)`

## Prerequisites

- Fixture mode offline (default); live mode needs provider URL + auth token env

## Steps

1. Load operations from contract.json
2. Fixture mode: validate consumer fixtures against schema rules offline
3. Live: replay interactions, compare status/body schema
4. Report drift per operation; gate on breaking drift

Run it (from the package root):

```bash
python3 skills/testing/contract-test-runner/scripts/run.py --help
python3 skills/testing/contract-test-runner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every operation checked; breaking drift BLOCKED, additive drift NEEDS_WORK.

## Failure modes

No contract -> BLOCKED. Provider unreachable (live) -> BLOCKED 'unverified-live', never pass.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-01 designer, C-03 codegen, E3 openapi_lint; E14 fixtures/agent-saas precedent

## Example

Fixture: POST /orders missing Idempotency-Key in consumer fixture -> FAIL with rule name.

## Test / dry-run

```bash
python3 -m pytest tests/skills/testing/test_contract_test_runner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
