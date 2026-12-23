---
name: capacitor-scaffolder
description: Use when scaffolding a Capacitor app plan (web assets + native shells + bridge APIs) for deferred-tier stacks. Skill ID Y-02 (Build). Integrates with: Consumes references/frameworks/ionic-capacitor.md + H-03; lanes from P-24-29; language pack languages/typescript. Overlap check: H-03 coordinates shells but generates no scaffold; P-24-02 scaffolds React Native, not Capacitor.
---

# Y-02 · capacitor-scaffolder

## Purpose

Generate a Capacitor scaffold plan: init/add/sync commands, platform set, bridge-API inventory checked against H-03 token rules, and mandatory native fallbacks — closing the Capacitor Build=none coverage cell.

## Inputs / Outputs

**Inputs**
- `app_name, platforms[android|ios], bridge_apis[{name,exposes_token}]`

**Outputs**
- `capacitor-scaffold-plan.json + capacitor-scaffold-plan.md`

## Prerequisites

- references/frameworks/ionic-capacitor.md read; H-03 hybrid-web-shell-coordinator contract available; Node 22+ on user machine

## Steps

1. Validate app_name and known platforms
2. Reject bridges exposing raw tokens (H-03)
3. Flag macOS-gated iOS platform
4. Emit plan pinned to Capacitor 8.7.2 Latest stable

Run it (from the package root):

```bash
python3 skills/Build/capacitor-scaffolder/scripts/run.py --help
python3 skills/Build/capacitor-scaffolder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with app name, known platforms, and token-free bridges; iOS yields NEEDS_WORK with macOS gate.

## Failure modes

Unknown platform or missing app -> BLOCKED. Token-exposing bridge -> NEEDS_WORK (H-03 violation).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes references/frameworks/ionic-capacitor.md + H-03; lanes from P-24-29; language pack languages/typescript. Overlap check: H-03 coordinates shells but generates no scaffold; P-24-02 scaffolds React Native, not Capacitor.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

app_name=Portal platforms[android] bridges[share] -> READY plan (cap add android, cap sync).

## Test / dry-run

```bash
python3 -m pytest tests/skills/Build/test_capacitor_scaffolder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
