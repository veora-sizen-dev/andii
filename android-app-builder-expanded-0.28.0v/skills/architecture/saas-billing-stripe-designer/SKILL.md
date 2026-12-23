---
name: saas-billing-stripe-designer
description: Use when designing SaaS billing (Stripe subscriptions, trials, dunning, mobile entitlements). Skill ID X-11 (Architecture). Integrates with: Backend billing design behind P-24-26 verifier and X-07 StoreKit designer; plans consumed by B-01 APIs.
---

# X-11 · saas-billing-stripe-designer

## Purpose

Design the billing domain: plans/prices, subscription lifecycle, trial/grace/dunning states, webhook handling, and entitlement projection to mobile.

## Inputs / Outputs

**Inputs**
- `plans[{name,price_id,interval}], lifecycle{trial_days,grace_days,dunning_attempts}, webhooks[], entitlement_projection`

**Outputs**
- `billing-plan.json + billing-plan.md`

## Prerequisites

- references/saas/README.md read; P-24-26 verification policy applies. Live Stripe keys are user-managed, never in the skill.

## Steps

1. Validate plans with price ids
2. Require webhook endpoints for subscription lifecycle events
3. Require entitlement projection to clients
4. Emit plan with dunning/grace rules

Run it (from the package root):

```bash
python3 skills/architecture/saas-billing-stripe-designer/scripts/run.py --help
python3 skills/architecture/saas-billing-stripe-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with priced plans, lifecycle webhooks, and client entitlement projection.

## Failure modes

Plan without price_id -> BLOCKED. No webhooks -> NEEDS_WORK (lifecycle would drift).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Backend billing design behind P-24-26 verifier and X-07 StoreKit designer; plans consumed by B-01 APIs. Language/framework packs: references/saas (server), languages/typescript (webhooks). Overlap check: Stripe count 0 in 0.26; P-24-26 verifies client policy, this designs the billing domain.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

Plans[starter,pro], trial 14d, webhooks[customer.subscription.updated] -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_saas_billing_stripe_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/saas/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
