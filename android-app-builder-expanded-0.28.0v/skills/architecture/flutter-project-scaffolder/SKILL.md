---
name: flutter-project-scaffolder
description: Use when starting a Flutter (Dart) app that needs platform-channel seams and golden tests from day one. Skill ID P-24-01 (Architecture). Integrates with: Consumes A-02 platform-strategy-decider choice of Flutter; feeds P-24-06 channel contracts and P-24-12 build runner.
---

# P-24-01 · flutter-project-scaffolder

## Purpose

Scaffold a Flutter app with versioned platform-channel seams, feature modules, and golden-test stubs.

## Inputs / Outputs

**Inputs**
- `app_name, features[]`

**Outputs**
- `module-manifest.json + pubspec.yaml/lib/test tree`

## Prerequisites

- languages/dart pack read; Flutter SDK only needed to build the result, not to scaffold

## Steps

1. Validate app/feature identifiers
2. Emit pubspec, main.dart, channel seam (lib/platform/channels.dart)
3. Emit per-feature widget + golden test stubs
4. Write README with build/test commands

Run it (from the package root):

```bash
python3 skills/architecture/flutter-project-scaffolder/scripts/run.py --help
python3 skills/architecture/flutter-project-scaffolder/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Manifest lists every emitted file; channel seam carries a schema version; invalid identifiers BLOCK.

## Failure modes

Missing app_name or invalid feature identifier -> BLOCKED naming the field. No scaffold is written on failure.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Consumes A-02 platform-strategy-decider choice of Flutter; feeds P-24-06 channel contracts and P-24-12 build runner. Language/framework packs: languages/dart. Overlap check: B-03/B-04 scaffold Swift/Kotlin only; no Flutter scaffolder existed (delta >80% new)..

## Example

app_name 'fieldops', features ['Jobs','Timesheet'] -> lib/features/Jobs.dart + golden test stub.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_flutter_project_scaffolder.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
