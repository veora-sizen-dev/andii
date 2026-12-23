---
name: passkey-biometric-flows
description: Use when adding passkey sign-in or biometric unlock to mobile clients per the B-07 contract. Skill ID E-05 (Security & privacy). Integrates with: B-07 auth-session-bridge, E3 ch.04 identity; E-06 storage.
---

# E-05 · passkey-biometric-flows

## Purpose

Implement passkey and biometric unlock flows (Android Credential Manager, iOS ASAuthorization).

## Inputs / Outputs

**Inputs**
- `flows spec JSON (from B-07), platform targets`

**Outputs**
- `Per-platform flow scaffolds (Kotlin/Swift step files), flow-matrix.json`

## Prerequisites

- B-07 auth-flows.json; backend WebAuthn endpoints declared

## Steps

1. Validate spec against B-07 claims/rotation rules
2. Generate Android steps: Credential Manager create/get + biometricPrompt unlock
3. Generate iOS steps: ASAuthorizationController + LAContext unlock
4. Emit matrix asserting biometric=unlock-only, passkey=auth

Run it (from the package root):

```bash
python3 skills/security/passkey-biometric-flows/scripts/run.py --help
python3 skills/security/passkey-biometric-flows/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Both platforms generated; matrix complete; downgrade rules present.

## Failure modes

Spec violates B-07 (biometric as sole auth) -> BLOCKED. Missing platform -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: B-07 auth-session-bridge, E3 ch.04 identity; E-06 storage

## Example

Spec oidc+passkey -> android/PasskeyFlow.kt.tmpl + ios/PasskeyFlow.swift.tmpl + matrix.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_passkey_biometric_flows.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
