---
name: ota-update-governance
description: Use when governing RN OTA and Capacitor shell asset updates (flags, rollback, store policy). Skill ID P-24-30 (Deployment). Integrates with: Governance over P-24-28 channels; flags via G-02, rollout policy aligned with F-06.
---

# P-24-30 · ota-update-governance

## Purpose

Validate OTA/shell update policies: staged rollout, automatic rollback triggers, store-policy compliance, and kill switch.

## Inputs / Outputs

**Inputs**
- `policy{staged_rollout_pct,rollback_on_crash_rate_pct,kill_switch,store_policy_ack,channels[]}`

**Outputs**
- `ota-governance.json`

## Prerequisites

- OTA channels defined (P-24-28); flags per G-02

## Steps

1. Validate policy fields
2. Require staged rollout <100% and a kill switch
3. Require rollback trigger and store-policy acknowledgement
4. Verdict from gaps

Run it (from the package root):

```bash
python3 skills/deployment/ota-update-governance/scripts/run.py --help
python3 skills/deployment/ota-update-governance/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with staged rollout, rollback trigger, kill switch, and policy ack.

## Failure modes

100% instant rollout or missing kill switch -> NEEDS_WORK naming the gap.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Governance over P-24-28 channels; flags via G-02, rollout policy aligned with F-06. Language/framework packs: languages/typescript. Overlap check: F-06 governs store rollouts; OTA/shell updates were ungoverned..

## Example

staged 10%, rollback 1%, kill_switch true, ack true -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_ota_update_governance.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
