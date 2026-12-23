---
name: rn-project-scaffolder
description: Use when starting a React Native (TypeScript, New Architecture/Expo) app with TurboModule specs. Skill ID P-24-02 (Architecture). Integrates with: Consumes A-02 choice of React Native; feeds P-24-06 TurboModule contracts and P-24-13 build runner.
---

# P-24-02 · rn-project-scaffolder

## Purpose

Scaffold a React Native TypeScript app with TurboModule spec seams, feature modules, and Jest tests.

## Inputs / Outputs

**Inputs**
- `app_name, features[]`

**Outputs**
- `module-manifest.json + package.json/src/__tests__ tree`

## Prerequisites

- languages/typescript pack read; Node/npm only needed to build the result

## Steps

1. Validate app/feature identifiers
2. Emit package.json (New Arch flags), App.tsx, TurboModuleSpec.ts
3. Emit per-feature component + Jest/RNTL test stubs
4. Write README with Metro/Jest commands

Run it (from the package root):

```bash
python3 skills/architecture/rn-project-scaffolder/scripts/run.py --help
python3 skills/architecture/rn-project-scaffolder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Manifest lists every emitted file; TurboModule spec is versioned; invalid identifiers BLOCK.

## Failure modes

Missing app_name or invalid feature identifier -> BLOCKED. No scaffold is written on failure.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes A-02 choice of React Native; feeds P-24-06 TurboModule contracts and P-24-13 build runner. Language/framework packs: languages/typescript. Overlap check: H-03 coordinates shells but never authored RN code; this is the authoring scaffolder..

## Example

app_name 'fieldops-rn', features ['Jobs'] -> src/features/Jobs.tsx + __tests__/Jobs.test.tsx.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_rn_project_scaffolder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
