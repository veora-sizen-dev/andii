---
name: mawi-capacitor-lanes
description: Use when releasing deferred-tier stacks (MAUI/Capacitor) with honest platform gates. Skill ID P-24-29 (Deployment). Integrates with: Deferred-tier arm of F-01; consumes dotnet-maui/ionic-capacitor modules.
---

# P-24-29 · mawi-capacitor-lanes

## Purpose

Generate release lanes for .NET MAUI and Ionic/Capacitor with explicit macOS gates for iOS targets.

## Inputs / Outputs

**Inputs**
- `stacks[] (maui|capacitor), targets[] (android|ios)`

**Outputs**
- `deferred-lanes.json + lanes-manifest.json`

## Prerequisites

- Deferred framework modules read; signing per F-02

## Steps

1. Validate stacks/targets known
2. Emit per-stack lanes
3. Mark ios targets macOS-gated (unverified-live off macOS)
4. Write manifest

Run it (from the package root):

```bash
python3 skills/deployment/mawi-capacitor-lanes/scripts/run.py --help
python3 skills/deployment/mawi-capacitor-lanes/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every stack/target has a lane; iOS lanes carry the macOS gate note.

## Failure modes

Unknown stack -> BLOCKED. iOS target without macOS note would BLOCK (generator always emits it).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Deferred-tier arm of F-01; consumes dotnet-maui/ionic-capacitor modules. Language/framework packs: languages/csharp, languages/typescript. Overlap check: Deferred modules had docs only, no lanes..

## Example

stacks[maui,capacitor] targets[android,ios] -> lanes READY with macOS gate on ios.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_mawi_capacitor_lanes.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
