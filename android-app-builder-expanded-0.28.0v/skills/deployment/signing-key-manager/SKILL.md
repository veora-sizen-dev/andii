---
name: signing-key-manager
description: Use when establishing Play App Signing / Apple distribution signing with a custody runbook. Skill ID F-02 (Deployment & release). Integrates with: E-02 secrets-scanner (verifies outputs), C-04, F-01; E11 signature precedent.
---

# F-02 · signing-key-manager

## Purpose

Document signing-key generation, custody, rotation, and recovery without ever storing secrets.

## Inputs / Outputs

**Inputs**
- `key policy JSON: key types, custodians, rotation cadence, store programme`

**Outputs**
- `signing-runbook.md, custody-register.json (fingerprints/public parts only), rotation plan`

## Prerequisites

- No private keys handled by this skill; keytool/openssl commands emitted as runbook steps

## Steps

1. Validate custodians + quorum (>=2) for release keys
2. Emit generation commands (keytool / cert signing request) as runbook text
3. Emit custody register template (alias, SHA-256 fingerprint placeholder, custodian, location)
4. Rotation plan tied to F-01 lanes + C-04 repackage

Run it (from the package root):

```bash
python3 skills/deployment/signing-key-manager/scripts/run.py --help
python3 skills/deployment/signing-key-manager/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Runbook complete; register has no secret material (scanner-verified); quorum enforced.

## Failure modes

Single custodian -> NEEDS_WORK (loss risk). Secret-shaped string in policy -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E-02 secrets-scanner (verifies outputs), C-04, F-01; E11 signature precedent

## Example

Policy 2 custodians -> runbook + register; register passes E-02 scan (0 findings).

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_signing_key_manager.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
