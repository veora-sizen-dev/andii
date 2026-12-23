---
name: saas-backup-observability
description: Use when designing SaaS backup/restore and observability (SLOs, traces, alerts). Skill ID X-14 (Deployment). Integrates with: Backend arm of G-04; drill evidence feeds F-06 rollout governance and E9 release-evidence gate.
---

# X-14 · saas-backup-observability

## Purpose

Design backup policy (RPO/RTO, PITR, restore drills) and observability (metrics/logs/traces, SLO alerts routed to mobile release gates).

## Inputs / Outputs

**Inputs**
- `backup{rpo_hours,rto_hours,pitr,restore_drill_days}, observability{metrics,logs,traces,slo_alerts[]}`

**Outputs**
- `backup-obs-plan.json + backup-obs-plan.md`

## Prerequisites

- references/saas/README.md read; G-04 observability-slo-alerts exists for clients

## Steps

1. Validate RPO/RTO sane (RTO>=RPO)
2. Require PITR and scheduled restore drills
3. Require metrics+logs+traces and >=1 SLO alert
4. Emit plan with drill calendar

Run it (from the package root):

```bash
python3 skills/deployment/saas-backup-observability/scripts/run.py --help
python3 skills/deployment/saas-backup-observability/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with PITR, drills, full telemetry, and SLO alerts.

## Failure modes

No restore drills -> NEEDS_WORK (untested backups are not backups).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Backend arm of G-04; drill evidence feeds F-06 rollout governance and E9 release-evidence gate. Language/framework packs: references/saas (server). Overlap check: G-04 covers client observability; backup/restore design did not exist.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

RPO 1h RTO 4h PITR drills 30d, SLO api-availability -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_saas_backup_observability.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/saas/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
