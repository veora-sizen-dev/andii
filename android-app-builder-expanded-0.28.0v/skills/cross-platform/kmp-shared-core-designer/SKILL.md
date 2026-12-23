---
name: kmp-shared-core-designer
description: Use when designing the KMP shared core (domain, data, DI) consumed by Compose and SwiftUI. Skill ID X-09 (Cross-platform). Integrates with: Deepens B-02 kmp-shared-module-scaffolder from scaffold to core design; exports governed by P-24-07.
---

# X-09 · kmp-shared-core-designer

## Purpose

Design the KMP shared module: domain layer, data layer, expect/actual seams, DI composition, and per-platform entry points.

## Inputs / Outputs

**Inputs**
- `layers{domain[],data[],di}, expect_actual[{declaration,android,ios}]`

**Outputs**
- `kmp-core-plan.json + kmp-core-plan.md`

## Prerequisites

- B-02 scaffold or new module; references/hybrid/README.md read

## Steps

1. Validate domain/data layers declared
2. Require expect/actual pairs complete (both platforms)
3. Flag platform types leaking into domain
4. Emit plan with entry points

Run it (from the package root):

```bash
python3 skills/cross-platform/kmp-shared-core-designer/scripts/run.py --help
python3 skills/cross-platform/kmp-shared-core-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with complete expect/actual pairs and a clean domain layer.

## Failure modes

Half-declared expect/actual -> BLOCKED naming it. Platform leak -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Deepens B-02 kmp-shared-module-scaffolder from scaffold to core design; exports governed by P-24-07. Language/framework packs: languages/kotlin. Overlap check: B-02 scaffolds files; shared-core layering/DI design is new.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

domain[Job,Repo], expect[Clock] both platforms -> READY plan.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_kmp_shared_core_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/hybrid/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
