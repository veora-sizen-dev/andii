---
name: observability-slo-alerts
description: Use when establishing dashboards, SLOs, and alerts for a shipped mobile+SaaS product. Skill ID G-04 (Monitoring, analytics & engagement). Integrates with: E3 ch.14 observability, E5 Langfuse tracing, G-01/G-02, F-06.
---

# G-04 · observability-slo-alerts

## Purpose

Wire OpenTelemetry traces/metrics and SLO alerts from mobile through backend.

## Inputs / Outputs

**Inputs**
- `observability spec JSON: services, signals, SLOs (metric, target, window), alerts`

**Outputs**
- `otel-config snippets (yaml), slo.json, alerts.md (routes + thresholds)`

## Prerequisites

- Service names declared; SLO targets numeric with windows

## Steps

1. Validate SLOs (target 0-1, window present, error budget)
2. Emit OTel collector/service snippets for backend + mobile SDK notes
3. Emit alert rules tied to F-06 halt metrics by name
4. Dashboards list (golden signals per service)

Run it (from the package root):

```bash
python3 skills/monitoring/observability-slo-alerts/scripts/run.py --help
python3 skills/monitoring/observability-slo-alerts/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

SLOs valid; alerts reference declared signals; rollout triggers resolvable.

## Failure modes

SLO without window -> BLOCKED. Alert on undeclared signal -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E3 ch.14 observability, E5 Langfuse tracing, G-01/G-02, F-06

## Example

SLO api-availability 99.9%/30d -> slo.json + alert 'burn-rate-fast' routed to oncall.

## Test / dry-run

```bash
python3 -m pytest tests/skills/monitoring/test_observability_slo_alerts.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
