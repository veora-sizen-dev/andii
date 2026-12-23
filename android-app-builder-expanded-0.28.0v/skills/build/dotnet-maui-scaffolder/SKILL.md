---
name: dotnet-maui-scaffolder
description: Use when scaffolding a .NET MAUI app plan (CommunityToolkit.Mvvm, multi-target) for deferred-tier stacks. Skill ID Y-01 (Build). Integrates with: Consumes references/frameworks/dotnet-maui.md + P-24-29 mawi-capacitor-lanes; storage rule from E-06 secure-storage contract; language pack languages/csharp. Overlap check: P-24-01/02 scaffold Flutter/RN only; no MAUI scaffolder existed.
---

# Y-01 · dotnet-maui-scaffolder

## Purpose

Generate a .NET MAUI scaffold plan: template command, MVVM choice, targets, secure-storage rule, and per-target build commands — closing the MAUI Build=none coverage cell.

## Inputs / Outputs

**Inputs**
- `app_name, targets[android|ios|windows|macos], mvvm?, secure_storage?`

**Outputs**
- `maui-scaffold-plan.json + maui-scaffold-plan.md`

## Prerequisites

- references/frameworks/dotnet-maui.md read; P-24-29 lanes consumed; dotnet SDK verified on user machine (absent here = unverified-live, plan only)

## Steps

1. Validate app_name and known targets
2. Default MVVM to CommunityToolkit.Mvvm
3. Flag secrets-in-Preferences and macOS-gated iOS targets
4. Emit plan with .NET 10 LTS floor

Run it (from the package root):

```bash
python3 skills/Build/dotnet-maui-scaffolder/scripts/run.py --help
python3 skills/Build/dotnet-maui-scaffolder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with app name, known targets, and no secret-storage violation; iOS target yields NEEDS_WORK with macOS gate.

## Failure modes

Unknown target or missing app -> BLOCKED. Secret in plain storage -> NEEDS_WORK naming the violation.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes references/frameworks/dotnet-maui.md + P-24-29 mawi-capacitor-lanes; storage rule from E-06 secure-storage contract; language pack languages/csharp. Overlap check: P-24-01/02 scaffold Flutter/RN only; no MAUI scaffolder existed.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

app_name=ShopApp targets[android,windows] -> READY plan (dotnet new maui, .NET 10 LTS floor).

## Test / dry-run

```bash
python3 -m pytest tests/skills/Build/test_dotnet_maui_scaffolder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
