---
name: push-notification-coordinator
description: Use when implementing push notifications end to end across mobile and backend. Skill ID G-03 (Monitoring, analytics & engagement). Integrates with: H-02 deep links, B-01 contracts (fan-out API), G-01 analytics events.
---

# G-03 · push-notification-coordinator

## Purpose

Coordinate FCM (Android) and APNs (iOS) push with backend fan-out and deep-link routing.

## Inputs / Outputs

**Inputs**
- `push spec JSON: topics, message types, deeplink routes, backend endpoint`

**Outputs**
- `Push contracts (token lifecycle, payload schema, permission flows), topic registry`

## Prerequisites

- Firebase/APNs project identifiers by name (no credentials embedded)

## Steps

1. Validate payload schema (title/body/data/deeplink) identical per platform
2. Emit Android: FCM service + permission steps; iOS: UNUserNotificationCenter + APNs token steps
3. Backend fan-out contract: targeting, idempotency key, receipts
4. Permission-denied + token-rotation handling per platform

Run it (from the package root):

```bash
python3 skills/monitoring/push-notification-coordinator/scripts/run.py --help
python3 skills/monitoring/push-notification-coordinator/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Payload schema shared; both platforms covered; token lifecycle complete.

## Failure modes

Platform missing -> BLOCKED. Payload drift -> BLOCKED naming field.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: H-02 deep links, B-01 contracts (fan-out API), G-01 analytics events

## Example

Topic 'order-updates' + payload v1 -> contracts for both platforms + fan-out contract.

## Test / dry-run

```bash
python3 -m pytest tests/skills/monitoring/test_push_notification_coordinator.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
