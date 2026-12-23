---
name: swift-kotlin-bridge-auditor
description: Use when auditing Swift/Kotlin bridging seams and Kotlin/Native exports for leaks. Skill ID P-24-10 (Cross-platform). Integrates with: Audits outputs of P-24-06 and P-24-07; complements E-01 hardening checker.
---

# P-24-10 · swift-kotlin-bridge-auditor

## Purpose

Audit bridging seams (headers, K/N exports, channel payloads) for unversioned exports, native retention, and missing error contracts.

## Inputs / Outputs

**Inputs**
- `seams[{name,kind,exports[],retains_native,versioned,error_contract}]`

**Outputs**
- `bridge-audit.json`

## Prerequisites

- Seam inventory from P-24-06/P-24-07 outputs

## Steps

1. Validate seams inventoried
2. Flag unversioned exports and native retention
3. Flag seams without an error contract
4. Verdict from findings

Run it (from the package root):

```bash
python3 skills/cross-platform/swift-kotlin-bridge-auditor/scripts/run.py --help
python3 skills/cross-platform/swift-kotlin-bridge-auditor/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with zero findings; every finding names its seam.

## Failure modes

No seams -> BLOCKED. Findings -> NEEDS_WORK (never silently READY).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Audits outputs of P-24-06 and P-24-07; complements E-01 hardening checker. Language/framework packs: languages/swift, languages/kotlin. Overlap check: E-01 checks app hardening; bridging-specific audit did not exist..

## Example

Seam 'jobs' retains_native=true, versioned=false -> NEEDS_WORK with 2 findings.

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_swift_kotlin_bridge_auditor.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
