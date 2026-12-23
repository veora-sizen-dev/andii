---
name: saas-api-versioning-i18n
description: Use when versioning SaaS APIs and localizing them (i18n/RTL) for global clients. Skill ID X-12 (Architecture). Integrates with: Contract governance over B-01 designs; locale/error rules consumed by P-24-09 and every client.
---

# X-12 · saas-api-versioning-i18n

## Purpose

Design API versioning (URL/header strategy, deprecation windows, sunset headers) plus i18n: locale negotiation, error catalogs, RTL rules.

## Inputs / Outputs

**Inputs**
- `versioning{strategy(url|header|media),current,deprecation_days}, locales[], rtl{required,error_catalog_shared}`

**Outputs**
- `api-versioning-plan.json + api-versioning-plan.md`

## Prerequisites

- references/saas/README.md read; P-24-09 localization catalogs exist

## Steps

1. Validate strategy/current version
2. Require deprecation window >= 90 days
3. Require error catalog shared across locales
4. Emit plan with mobile-client migration notes

Run it (from the package root):

```bash
python3 skills/architecture/saas-api-versioning-i18n/scripts/run.py --help
python3 skills/architecture/saas-api-versioning-i18n/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with a stated strategy, >=90d deprecation, and shared error catalog.

## Failure modes

No strategy -> BLOCKED. Short deprecation -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Contract governance over B-01 designs; locale/error rules consumed by P-24-09 and every client. Language/framework packs: languages/typescript (reference server), all client packs (consumption). Overlap check: B-01 designs APIs; versioning/deprecation/i18n governance is new.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

header strategy v2026-12, 180d deprecation, locales[en,ar,de], RTL on -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/architecture/test_saas_api_versioning_i18n.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/saas/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
