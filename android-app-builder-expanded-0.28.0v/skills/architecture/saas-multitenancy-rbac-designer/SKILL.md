---
name: saas-multitenancy-rbac-designer
description: Use when designing multi-tenancy and RBAC for a global mobile SaaS. Skill ID X-10 (Architecture). Integrates with: SaaS core design feeding B-01 API contracts and B-07 auth-session-bridge; tenant claims consumed by all clients.
---

# X-10 · saas-multitenancy-rbac-designer

## Purpose

Design tenant isolation (shared-db/schema-per-tenant choice), membership roles/permissions matrix, and token-claim propagation to mobile clients.

## Inputs / Outputs

**Inputs**
- `tenancy{model(shared|schema|database),isolation_key}, roles[{name,permissions[]}], memberships_required`

**Outputs**
- `tenancy-rbac-plan.json + tenancy-rbac-plan.md`

## Prerequisites

- references/saas/README.md read; auth approach from B-07 preferred

## Steps

1. Validate tenancy model known
2. Require isolation key on every tenant-scoped resource rule
3. Check every role has >=1 permission and admin exists
4. Emit plan with claim propagation (tid/roles in access token)

Run it (from the package root):

```bash
python3 skills/architecture/saas-multitenancy-rbac-designer/scripts/run.py --help
python3 skills/architecture/saas-multitenancy-rbac-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with isolation enforced and a complete roles matrix.

## Failure modes

No isolation key -> BLOCKED (cross-tenant leak risk). Role without permissions -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

SaaS core design feeding B-01 API contracts and B-07 auth-session-bridge; tenant claims consumed by all clients. Language/framework packs: languages/kotlin, languages/swift, languages/typescript (claim consumption). Overlap check: Multi-tenancy/RBAC counts were 0 in 0.26; B-07 covers sessions, not tenancy design.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

shared-db + tid claim, roles[owner,admin,member] -> READY plan.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_saas_multitenancy_rbac_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/saas/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
