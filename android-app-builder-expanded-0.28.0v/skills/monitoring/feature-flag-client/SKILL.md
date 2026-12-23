---
name: feature-flag-client
description: Use when consuming feature flags consistently in mobile clients and backend. Skill ID G-02 (Monitoring, analytics & engagement). Integrates with: F-06 rollout triggers, G-04 signals, E3 ch.10 resilience; E5 Langfuse flag precedent.
---

# G-02 · feature-flag-client

## Purpose

Provide remote-config/feature-flag client patterns (flags, kill switches, targeted rollout).

## Inputs / Outputs

**Inputs**
- `flag spec JSON: flags (key, type, default, owners), targeting rules`

**Outputs**
- `Flag contracts per platform (Kotlin/Swift + backend), flags.json registry`

## Prerequisites

- Flag keys namespaced; defaults must be safe-off for kill switches

## Steps

1. Validate keys/types/defaults; kill switches default OFF
2. Emit client contracts: getBool/getString with cached defaults + refresh hook
3. Backend contract: evaluation order + audit log fields
4. Registry emitted for H-01 parity checks

Run it (from the package root):

```bash
python3 skills/monitoring/feature-flag-client/scripts/run.py --help
python3 skills/monitoring/feature-flag-client/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every flag typed+defaulted; kill-switch semantics asserted; registry emitted.

## Failure modes

Untyped flag -> BLOCKED. Kill switch default ON -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: F-06 rollout triggers, G-04 signals, E3 ch.10 resilience; E5 Langfuse flag precedent

## Example

Flag 'new_checkout' bool default false (kill switch) -> contracts + registry entry.

## Test / dry-run

```bash
python3 -m pytest tests/skills/monitoring/test_feature_flag_client.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
