---
name: shared-cicd-security-release
description: Use when designing the shared CI/CD + security release pipeline for all stacks. Skill ID X-15 (Deployment). Integrates with: Unifies F-01 lanes + F-03 CI builder + E-04/E-02 scanners into one release governance plan.
---

# X-15 · shared-cicd-security-release

## Purpose

Design one governed pipeline: per-stack build/test lanes, SAST/dependency/secrets gates, signing custody, phased rollout, and rollback triggers.

## Inputs / Outputs

**Inputs**
- `stacks[], gates{sast,dependency_scan,secrets_scan,license_scan}, signing{custody,rotation_days}, rollout{stages[],rollback_triggers[]}`

**Outputs**
- `cicd-security-plan.json + cicd-security-plan.md`

## Prerequisites

- references/shared/README.md read; F-01/F-03 exist per-stack — this unifies their gates

## Steps

1. Validate stacks and gates (all four gates required)
2. Require signing custody + rotation <= 365d
3. Require >=2 rollout stages with rollback triggers
4. Emit unified pipeline plan

Run it (from the package root):

```bash
python3 skills/deployment/shared-cicd-security-release/scripts/run.py --help
python3 skills/deployment/shared-cicd-security-release/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with all gates on, custody defined, staged rollout with rollback.

## Failure modes

Any gate off -> NEEDS_WORK naming it. Single-stage 100% rollout -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Unifies F-01 lanes + F-03 CI builder + E-04/E-02 scanners into one release governance plan. Language/framework packs: all language packs (per-stack lanes). Overlap check: F-01/F-03 are per-stack emitters; cross-stack gate governance is new.. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

Stacks[android,ios,flutter], gates all on, custody[ci-secrets], stages[internal,10%,100%] -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_shared_cicd_security_release.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/shared/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
