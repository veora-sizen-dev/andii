---
name: android-feature-module-scaffolder
description: Use when adding a feature module to a Kotlin/Compose Android app (or reviewing the generated shape). Skill ID B-04 (Architecture & contracts). Integrates with: E2 references/android-saas/templates/feature-module/; E1 scripts/ui_ux/scaffold_screen.py.
---

# B-04 · android-feature-module-scaffolder

## Purpose

Scaffold Compose feature modules aligned to the android-saas templates through one governed entry point.

## Inputs / Outputs

**Inputs**
- `module spec JSON: feature name, package, needs (repo/usecase/nav/screen)`

**Outputs**
- `Gradle module files + Kotlin sources from templates, module manifest`

## Prerequisites

- Target dir empty or --force; templates from references/android-saas/ present in package

## Steps

1. Validate feature name/package
2. Delegate to package templates (FeatureContract/Repository/Screen/ViewModel + tests)
3. Fill package/name placeholders; never overwrite without --force
4. Emit manifest mapping generated files to templates

Run it (from the package root):

```bash
python3 skills/architecture/android-feature-module-scaffolder/scripts/run.py --help
python3 skills/architecture/android-feature-module-scaffolder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

All six template outputs generated with correct package; manifest emitted.

## Failure modes

Template missing in package -> BLOCKED naming it. Bad package name -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E2 references/android-saas/templates/feature-module/; E1 scripts/ui_ux/scaffold_screen.py

## Example

Feature 'billing' -> billing/ module: BillingContract.kt, BillingRepository.kt, BillingScreen.kt + 2 tests.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_android_feature_module_scaffolder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
