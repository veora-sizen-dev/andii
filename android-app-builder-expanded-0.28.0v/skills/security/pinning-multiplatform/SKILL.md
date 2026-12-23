---
name: pinning-multiplatform
description: Use when emitting certificate-pinning configs for every stack plus a rotation runbook. Skill ID P-24-22 (Security). Integrates with: Generates what E-01 checks; secret material handling per F-02 signing-key-manager.
---

# P-24-22 · pinning-multiplatform

## Purpose

Emit per-stack pinning configs (OkHttp, URLSession, Dart SecurityContext, RN native) with backup pins and a rotation runbook.

## Inputs / Outputs

**Inputs**
- `hosts[{host,primary_spki_sha256[],backup_spki_sha256[]}]`

**Outputs**
- `pinning-configs.json + pinning-runbook.md`

## Prerequisites

- Host certificates inventoried; E-01 hardening baseline read

## Steps

1. Validate hosts with primary+backup pins (SPKI SHA-256, base64, 44 chars)
2. Emit per-stack config snippets
3. Emit rotation runbook (dual-pin window, expiry alerts)
4. Flag hosts without backup pins

Run it (from the package root):

```bash
python3 skills/security/pinning-multiplatform/scripts/run.py --help
python3 skills/security/pinning-multiplatform/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when every host has primary and backup pins; single-pin hosts NEEDS_WORK.

## Failure modes

Malformed pin -> BLOCKED naming the host. Missing backup -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Generates what E-01 checks; secret material handling per F-02 signing-key-manager. Language/framework packs: languages/kotlin, languages/swift, languages/dart, languages/typescript. Overlap check: E-01 checks posture; generating per-stack pinning is new..

## Example

api.example.com primary+backup -> configs for 4 stacks + runbook READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_pinning_multiplatform.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
