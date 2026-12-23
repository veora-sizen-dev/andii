---
name: ios-storekit-entitlement-designer
description: Use when designing StoreKit 2 entitlements and subscription sync for iOS. Skill ID X-07 (Security). Integrates with: iOS product arm of P-24-26 entitlement-billing-verifier; sync via B-07 auth-session-bridge identity.
---

# X-07 · ios-storekit-entitlement-designer

## Purpose

Design StoreKit 2 products/entitlements: product catalog, entitlement mapping, transaction verification, restore, and cross-platform sync hooks.

## Inputs / Outputs

**Inputs**
- `products[{id,kind(subscription|non_consuming),tier}], entitlements[{tier,product_ids[]}], server_verify, restore`

**Outputs**
- `storekit-plan.json + storekit-plan.md`

## Prerequisites

- Product catalog defined; references/ios/README.md read. Live App Store Connect setup is manual (documented, not faked).

## Steps

1. Validate products/entitlements
2. Require server_verify and restore (mirrors P-24-26 policy)
3. Check every tier maps to >=1 product
4. Emit plan with sync notes

Run it (from the package root):

```bash
python3 skills/security/ios-storekit-entitlement-designer/scripts/run.py --help
python3 skills/security/ios-storekit-entitlement-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with server verification, restore, and full tier coverage.

## Failure modes

Tier without product -> BLOCKED. Client-only verification -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

iOS product arm of P-24-26 entitlement-billing-verifier; sync via B-07 auth-session-bridge identity. Language/framework packs: languages/swift. Overlap check: P-24-26 verifies policy generically; StoreKit 2 product design is new (StoreKit count 1).. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

Products[pro_monthly,pro_yearly] tier pro -> READY plan.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_ios_storekit_entitlement_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/ios/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
