---
name: plugin-supply-chain-auditor
description: Use when auditing Flutter pub / RN native / MAUI plugin supply chains. Skill ID P-24-25 (Security). Integrates with: Plugin-ecosystem arm of C-05 vulnerability scanner and E-07 license clearance.
---

# P-24-25 · plugin-supply-chain-auditor

## Purpose

Audit plugin dependencies (pub, RN native modules, MAUI handlers) for pins, licenses, and known-vulnerable versions.

## Inputs / Outputs

**Inputs**
- `plugins[{name,ecosystem,version,pinned,license,vulnerable}]`

**Outputs**
- `plugin-audit.json`

## Prerequisites

- Plugin inventories per ecosystem; C-05/E-07 reports for native graphs

## Steps

1. Validate ecosystems known
2. Flag unpinned versions
3. Flag missing/unknown licenses and vulnerable pins
4. Verdict from findings

Run it (from the package root):

```bash
python3 skills/security/plugin-supply-chain-auditor/scripts/run.py --help
python3 skills/security/plugin-supply-chain-auditor/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with pinned, licensed, non-vulnerable plugins.

## Failure modes

No plugins -> BLOCKED. Findings -> NEEDS_WORK naming each plugin.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Plugin-ecosystem arm of C-05 vulnerability scanner and E-07 license clearance. Language/framework packs: languages/dart, languages/typescript, languages/csharp. Overlap check: C-05/E-07 cover Gradle/SPM/npm graphs; plugin ecosystems are new..

## Example

pub cached_network_image 3.4.1 pinned MIT -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_plugin_supply_chain_auditor.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
