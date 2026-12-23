---
name: hybrid-web-shell-coordinator
description: Use when a product includes a web/hybrid shell alongside native apps and shared backend contracts. Skill ID H-03 (Cross-platform & hybrid coordination). Integrates with: B-01, B-07, E8 hybrid doctrine, H-01; counterpart to B-03/B-04.
---

# H-03 · hybrid-web-shell-coordinator

## Purpose

Coordinate Capacitor-style hybrid web shells (assets, bridge APIs, store compliance) as counterparts.

## Inputs / Outputs

**Inputs**
- `shell spec JSON: framework (capacitor), routes, bridge APIs, native fallbacks`

**Outputs**
- `Shell contract (bridge API list, asset/version policy), compliance checklist`

## Prerequisites

- Shell declared as counterpart; native fallbacks required for store-policy-sensitive flows

## Steps

1. Validate bridge APIs against B-01 contract + B-07 auth (no token leakage to web layer beyond spec)
2. Emit bridge contract + versioning policy (shell updates vs store releases)
3. Compliance checklist: payments/auth/accounts must route natively where store rules require
4. Parity hooks for H-01 (shell capabilities registered)

Run it (from the package root):

```bash
python3 skills/cross-platform/hybrid-web-shell-coordinator/scripts/run.py --help
python3 skills/cross-platform/hybrid-web-shell-coordinator/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Bridge APIs validated; native-fallback flows declared; checklist complete.

## Failure modes

Bridge exposing raw tokens -> BLOCKED. Store-sensitive flow in shell without fallback -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-01, B-07, E8 hybrid doctrine, H-01; counterpart to B-03/B-04

## Example

Shell spec bridge[share, analytics] + checkout=native-fallback -> contract + checklist emitted.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_hybrid_web_shell_coordinator.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
