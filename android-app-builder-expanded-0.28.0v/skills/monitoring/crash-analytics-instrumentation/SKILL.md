---
name: crash-analytics-instrumentation
description: Use when adding Sentry/Crashlytics-class crash+analytics instrumentation consistently across platforms. Skill ID G-01 (Monitoring, analytics & engagement). Integrates with: E-03 privacy inventory (declared data), G-04 observability, A-05 risks.
---

# G-01 · crash-analytics-instrumentation

## Purpose

Wire crash reporting and analytics SDKs behind one facade for Android and iOS.

## Inputs / Outputs

**Inputs**
- `instrumentation spec JSON: vendor(s), events taxonomy, PII policy, platforms`

**Outputs**
- `Facade contracts (Kotlin/Swift interfaces + no-op), wiring guide, event taxonomy JSON`

## Prerequisites

- Spec declares PII scrubbing; vendor SDKs installed by project (not vendored here)

## Steps

1. Validate taxonomy (event names, required props, no PII keys)
2. Emit facade: track/crash/identity methods + Android/iOS wiring steps
3. PII guardrails: blocklist keys, scrubbing hook requirement
4. Consent gate note (analytics only after consent where required)

Run it (from the package root):

```bash
python3 skills/monitoring/crash-analytics-instrumentation/scripts/run.py --help
python3 skills/monitoring/crash-analytics-instrumentation/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Both platforms have facade+wiring; PII blocklist enforced in validator.

## Failure modes

PII-shaped event prop (email/token) -> BLOCKED. Single-platform spec -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E-03 privacy inventory (declared data), G-04 observability, A-05 risks

## Example

Spec sentry+events[screen_view, order_created] -> facades for both platforms, taxonomy validated.

## Test / dry-run

```bash
python3 -m pytest tests/skills/monitoring/test_crash_analytics_instrumentation.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
