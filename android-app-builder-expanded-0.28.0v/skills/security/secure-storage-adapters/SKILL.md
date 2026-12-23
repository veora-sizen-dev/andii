---
name: secure-storage-adapters
description: Use when implementing the E-06 secure-storage contract concretely per stack. Skill ID P-24-23 (Security). Integrates with: Implements E-06 contract per stack; signing material per F-02.
---

# P-24-23 · secure-storage-adapters

## Purpose

Emit concrete secure-storage adapters (AndroidKeyStore, Keychain, MMKV-crypt, Drift/SQLCipher) satisfying the E-06 classification contract.

## Inputs / Outputs

**Inputs**
- `items[{name,classification,storage}]`

**Outputs**
- `storage-adapters.json + storage-adapters.md`

## Prerequisites

- E-06 secure-storage-bridge contract; item classifications

## Steps

1. Validate items classified
2. Reject secrets in plaintext stores (BLOCKED)
3. Map each item to its stack adapter + protection class
4. Emit adapter specs

Run it (from the package root):

```bash
python3 skills/security/secure-storage-adapters/scripts/run.py --help
python3 skills/security/secure-storage-adapters/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when every secret lands on a hardware-backed store.

## Failure modes

Secret in sharedpreferences/userdefaults/plaintext -> BLOCKED naming the item.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Implements E-06 contract per stack; signing material per F-02. Language/framework packs: languages/kotlin, languages/swift, languages/dart. Overlap check: E-06 specifies the contract; concrete adapters are new..

## Example

Item refresh_token[secret,keychain] -> adapters for 4 stacks READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_secure_storage_adapters.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
