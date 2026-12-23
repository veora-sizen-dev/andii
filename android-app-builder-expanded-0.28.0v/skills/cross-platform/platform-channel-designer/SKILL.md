---
name: platform-channel-designer
description: Use when designing versioned Flutter channels or RN TurboModules with payload schemas. Skill ID P-24-06 (Cross-platform). Integrates with: Implements interop-contracts.md; consumed by P-24-01/P-24-02 scaffold seams and P-24-10 bridge auditor.
---

# P-24-06 · platform-channel-designer

## Purpose

Design versioned interop contracts (methods, args, results, error codes) for Flutter platform channels and RN TurboModules.

## Inputs / Outputs

**Inputs**
- `channel, platform (flutter|rn), methods[{name,args,result,version}]`

**Outputs**
- `channel-contract.md + channel-contract.json`

## Prerequisites

- references/integration/interop-contracts.md read

## Steps

1. Validate channel/method names
2. Require a version per method
3. Emit contract with payload schemas and error model
4. Record backward-compatibility rule

Run it (from the package root):

```bash
python3 skills/cross-platform/platform-channel-designer/scripts/run.py --help
python3 skills/cross-platform/platform-channel-designer/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every method versioned with args/result; unversioned methods BLOCK.

## Failure modes

Method without version -> BLOCKED naming it. Duplicate method names -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Implements interop-contracts.md; consumed by P-24-01/P-24-02 scaffold seams and P-24-10 bridge auditor. Language/framework packs: languages/dart, languages/typescript. Overlap check: Interop doc described contracts; no designer/generator existed..

## Example

Channel 'battery' v1: getLevel{}->{percent:int} with ERR_UNAVAILABLE.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_platform_channel_designer.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
