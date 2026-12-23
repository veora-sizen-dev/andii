---
name: backend-deploy-promoter
description: Use when deploying/promoting SaaS backend services with gated environments. Skill ID F-04 (Deployment & release). Integrates with: E3 ch.12 deployment, E4 nestjs-production migrations/backups; F-03 CI.
---

# F-04 · backend-deploy-promoter

## Purpose

Promote backend builds dev to staging to prod with migrations, health checks, and rollback.

## Inputs / Outputs

**Inputs**
- `deploy spec JSON: service, environments, migration steps, health endpoint`

**Outputs**
- `promotion plan (ordered steps + rollback), deploy-manifest.json`

## Prerequisites

- --dry-run default; live needs deploy credentials via env + target URLs

## Steps

1. Validate env chain (no prod without staging)
2. Emit ordered plan: build(C-04-style bundle) -> migrate(E4 style) -> deploy -> health-check -> promote
3. Rollback plan per step (migrations reversible or forward-fix noted)
4. Dry-run prints commands with env NAMES only

Run it (from the package root):

```bash
python3 skills/deployment/backend-deploy-promoter/scripts/run.py --help
python3 skills/deployment/backend-deploy-promoter/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Plan ordered + reversible notes; prod gated behind staging health; no secrets embedded.

## Failure modes

Prod-first chain -> BLOCKED. Irreversible migration without note -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E3 ch.12 deployment, E4 nestjs-production migrations/backups; F-03 CI

## Example

dev->staging->prod: 5-step plan, rollback = redeploy previous bundle + down-migration note.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_backend_deploy_promoter.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
