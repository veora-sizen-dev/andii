---
name: saas-privacy-gdpr-180707
description: Use when checking GDPR and Algeria Law 18-07 privacy readiness for a global SaaS. Skill ID X-13 (Security). Integrates with: SaaS regulation arm of E-03 privacy-manifest-generator; store declarations (P-24-05) consume its outputs.
---

# X-13 · saas-privacy-gdpr-180707

## Purpose

Validate privacy readiness: data inventory, lawful bases/consent, DSAR/export+erase flows, retention, breach process, Law 18-07 registration notes (INPDP).

## Inputs / Outputs

**Inputs**
- `inventory[{data,base,purpose,retention_days}], dsar{export,erase}, breach{process_72h}, law1807{registration_notes,transfer_basis}`

**Outputs**
- `privacy-reg-report.json`

## Prerequisites

- Data inventory drafted; references/saas/README.md read. Legal advice is out of scope — this is an engineering readiness check.

## Steps

1. Validate inventory with bases and retention
2. Require export+erase DSAR flows
3. Require 72h breach process
4. Flag transfers without a stated basis (Law 18-07/GDPR Ch. V)

Run it (from the package root):

```bash
python3 skills/security/saas-privacy-gdpr-180707/scripts/run.py --help
python3 skills/security/saas-privacy-gdpr-180707/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with inventory, DSAR, breach process, and transfer bases complete.

## Failure modes

Missing DSAR -> NEEDS_WORK. Unbased transfer -> NEEDS_WORK naming the data.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

SaaS regulation arm of E-03 privacy-manifest-generator; store declarations (P-24-05) consume its outputs. Language/framework packs: references/saas (server), all client packs (consent UI). Overlap check: GDPR/18-07 counts 0 in 0.26; E-03 generates store manifests, not regulatory readiness.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

Inventory complete, DSAR both flows, breach 72h, transfers EU SCCs -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_saas_privacy_gdpr_180707.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/saas/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
