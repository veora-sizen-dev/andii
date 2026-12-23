---
name: auth-session-bridge
description: Use when designing login/session/refresh/logout flows that must behave the same on every platform. Skill ID B-07 (Architecture & contracts). Integrates with: E3 ch.04/ch.05 + jwt_conformance.py, E2 session-security.md; feeds E-05, E-06.
---

# B-07 · auth-session-bridge

## Purpose

Specify OIDC/passkey/biometric session flows identically for Android, iOS, and backend.

## Inputs / Outputs

**Inputs**
- `auth spec JSON: flows enabled (oidc/passkey/biometric), token lifetimes, tenant mode`

**Outputs**
- `auth-flows.json (per-platform step tables), backend-claims contract, threat notes`

## Prerequisites

- Backend identity choice from E3 (Keycloak/BaaS/custom)

## Steps

1. Emit per-platform flow tables: Android (Credential Manager/Browser), iOS (ASAuthorization), backend (JWKS claims)
2. Assert identical claim names, refresh rotation, and revocation semantics
3. Attach downgrade rules (biometric is unlock, not identity proof alone)
4. Emit contract consumed by E-05/E-06

Run it (from the package root):

```bash
python3 skills/architecture/auth-session-bridge/scripts/run.py --help
python3 skills/architecture/auth-session-bridge/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

All platforms declare same claims + rotation; biometric role correctly scoped.

## Failure modes

Platform missing for an enabled flow -> BLOCKED. Refresh rotation off -> NEEDS_WORK (security).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E3 ch.04/ch.05 + jwt_conformance.py, E2 session-security.md; feeds E-05, E-06

## Example

OIDC+passkey on -> 3 flow tables, refresh rotation required, biometric=local-unlock only.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_auth_session_bridge.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
