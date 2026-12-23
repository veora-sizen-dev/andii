---
name: secure-storage-bridge
description: Use when designing token/PII storage identically on Android and iOS. Skill ID E-06 (Security & privacy). Integrates with: B-06 data models, B-07 auth flows, E2 session-security.
---

# E-06 · secure-storage-bridge

## Purpose

Specify unified secure storage: Keystore/Keychain keys protecting encrypted local stores.

## Inputs / Outputs

**Inputs**
- `storage spec JSON: items (tokens/pii), encryption, accessibility/flags`

**Outputs**
- `storage-contract.json, per-platform key/encryption step files (md+code templates)`

## Prerequisites

- B-07 session spec; threat notes from A-05

## Steps

1. Classify items (secret vs sensitive vs public)
2. Emit Android: Keystore key + encrypted store steps; iOS: Keychain access levels
3. Assert no secret in plain DataStore/UserDefaults/SharedPreferences
4. Emit contract consumed by B-06/B-07 implementations

Run it (from the package root):

```bash
python3 skills/security/secure-storage-bridge/scripts/run.py --help
python3 skills/security/secure-storage-bridge/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every secret item has platform mechanism; plain-storage secrets BLOCKED.

## Failure modes

Secret assigned to plain store -> BLOCKED naming item. Missing classification -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-06 data models, B-07 auth flows, E2 session-security

## Example

refresh_token=secret -> Android Keystore+encrypted, iOS Keychain when-unlocked-device-only.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_secure_storage_bridge.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
