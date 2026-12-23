---
name: localization-pipeline
description: Use when generating Android/iOS/ARB/RN localization catalogues from one source. Skill ID P-24-09 (Cross-platform). Integrates with: Implements consistency.md localization rule; extends E1 Android RTL handling to all stacks.
---

# P-24-09 · localization-pipeline

## Purpose

Generate per-locale catalogues (Android XML, iOS strings, Flutter ARB, RN JSON) from one key source and flag missing translations.

## Inputs / Outputs

**Inputs**
- `source_locale, locales[], keys{key:{locale:text}}`

**Outputs**
- `catalogues per locale (.json in report) + localization.md`

## Prerequisites

- String keys extracted from the app; no build tooling

## Steps

1. Validate source locale present in locales
2. Check every key has every locale
3. Emit per-locale catalogues
4. List missing translations as findings

Run it (from the package root):

```bash
python3 skills/cross-platform/localization-pipeline/scripts/run.py --help
python3 skills/cross-platform/localization-pipeline/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when every key is translated in every locale; gaps enumerated.

## Failure modes

Missing translations -> NEEDS_WORK with key:locale list. No keys -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Implements consistency.md localization rule; extends E1 Android RTL handling to all stacks. Language/framework packs: all language packs (catalogue formats). Overlap check: E1 covered Android RTL only; multi-format generation + completeness is new..

## Example

keys{home:{en:'Home',de:'Start'}} locales[en,de] -> READY with 2 catalogues.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_localization_pipeline.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
