---
name: risk-threat-modeler
description: Use when a product needs a per-product threat model before architecture is frozen. Skill ID A-05 (Planning & product definition). Integrates with: E3 backend security chapters, E-01 mobile-hardening-checker consumes risks.json.
---

# A-05 · risk-threat-modeler

## Purpose

Generate a STRIDE threat model and risk register tailored to the planned product.

## Inputs / Outputs

**Inputs**
- `prd.md/requirements.json, architecture summary (JSON or MD)`

**Outputs**
- `threat-model.md (STRIDE per component), risks.json (likelihood x impact, mitigations)`

## Prerequisites

- Requirements + architecture description

## Steps

1. Enumerate components and trust boundaries from architecture
2. Apply STRIDE per boundary
3. Score risks likelihood x impact; attach mitigations and owners
4. Emit threat model + risk register; flag unmitigated high risks

Run it (from the package root):

```bash
python3 skills/planning/risk-threat-modeler/scripts/run.py --help
python3 skills/planning/risk-threat-modeler/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every trust boundary has STRIDE entries; high risks have mitigations or explicit acceptance.

## Failure modes

No trust boundaries found -> BLOCKED. High risk without mitigation -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E3 backend security chapters, E-01 mobile-hardening-checker consumes risks.json

## Example

Input: Android app + NestJS API. Output: spoofing (token theft), tampering (deep-link), DoS (sync storms) entries with mitigations.

## Test / dry-run

```bash
python3 -m pytest tests/skills/planning/test_risk_threat_modeler.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
