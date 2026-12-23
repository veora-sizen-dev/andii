---
name: secrets-scanner
description: Use when checking that no secret material leaks into source, bundles, or logs. Skill ID E-02 (Security & privacy). Integrates with: C-04 packager key scan, F-02 signing custody; E11 fixture precedent (no private key packaged).
---

# E-02 · secrets-scanner

## Purpose

Scan repositories and artifacts for leaked keys/tokens with redacted reporting.

## Inputs / Outputs

**Inputs**
- `target dir(s), optional allowlist JSON`

**Outputs**
- `secrets-report.json (file, rule, redacted snippet, severity)`

## Prerequisites

- None (stdlib regex + entropy heuristic)

## Steps

1. Walk files (skip binaries/archives by extension+size caps)
2. Apply rules: AWS keys, private-key headers, JWTs, generic high-entropy assignments
3. Redact snippets (first4...last2) in report; full values never printed
4. Gate: any private-key/AWS finding -> BLOCKED

Run it (from the package root):

```bash
python3 skills/security/secrets-scanner/scripts/run.py --help
python3 skills/security/secrets-scanner/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Scan coverage counted; findings redacted; clean scan says so with file count.

## Failure modes

Unreadable path -> NEEDS_WORK entry. Findings -> BLOCKED/NEEDS_WORK by severity.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: C-04 packager key scan, F-02 signing custody; E11 fixture precedent (no private key packaged)

## Example

Fixture dir with fake PRIVATE KEY block -> 1 BLOCKED finding, snippet redacted.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_secrets_scanner.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
