---
name: entitlement-billing-verifier
description: Use when verifying Play Billing / StoreKit / RN-IAP entitlement sync and receipt checks. Skill ID P-24-26 (Security). Integrates with: Closes the 0.23 gaps-audit billing hole; consumes B-01 contracts, feeds F-06 rollout governance.
---

# P-24-26 · entitlement-billing-verifier

## Purpose

Validate billing entitlement specs: server-side receipt verification, restore flow, grace periods, and cross-platform entitlement sync.

## Inputs / Outputs

**Inputs**
- `stores{play{server_verify,restore,grace_days},appstore{server_verify,restore,grace_days},rn{server_verify,restore}}`

**Outputs**
- `billing-verification.json`

## Prerequisites

- Billing products defined; B-01 API contracts for verification endpoints

## Steps

1. Validate stores present
2. Require server-side verification + restore on every store
3. Flag grace periods > 30 days
4. Verdict from gaps

Run it (from the package root):

```bash
python3 skills/security/entitlement-billing-verifier/scripts/run.py --help
python3 skills/security/entitlement-billing-verifier/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when every store verifies server-side and supports restore.

## Failure modes

Client-only verification -> NEEDS_WORK naming the store (security gap). Missing store -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Closes the 0.23 gaps-audit billing hole; consumes B-01 contracts, feeds F-06 rollout governance. Language/framework packs: languages/kotlin, languages/swift, languages/typescript. Overlap check: No billing capability existed; this is the verifier spec..

## Example

play+appstore server_verify+restore, grace 7d -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_entitlement_billing_verifier.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
