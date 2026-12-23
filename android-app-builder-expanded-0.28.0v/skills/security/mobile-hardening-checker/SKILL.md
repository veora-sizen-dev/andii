---
name: mobile-hardening-checker
description: Use when auditing Android/iOS client hardening before release. Skill ID E-01 (Security & privacy). Integrates with: A-05 threat model, E2 session-security, E3 ch.13; feeds E9 evidence.
---

# E-01 · mobile-hardening-checker

## Purpose

Run MASVS-aligned mobile hardening checks: pinning, secure storage, flags, WebView, deep links.

## Inputs / Outputs

**Inputs**
- `project dir (--scan) or posture JSON: pinning, storage, debuggable, webview, deeplink settings`

**Outputs**
- `hardening-report.json (checks, severity, remediation)`

## Prerequisites

- Posture JSON or scannable sources; no device needed for static tier

## Steps

1. Evaluate posture checks (TLS pinning declared, debuggable off in release, FLAG_SECURE policy, WebView JS/file access, exported components, deep-link verification)
2. Scan sources for markers (debuggable true, cleartextTraffic, Keychain accessibility)
3. Score severities; gate criticals
4. Emit remediations mapped to E3 security chapters

Run it (from the package root):

```bash
python3 skills/security/mobile-hardening-checker/scripts/run.py --help
python3 skills/security/mobile-hardening-checker/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every check verdicted pass/fail/unknown; unknowns never counted as pass.

## Failure modes

No inputs -> BLOCKED. Critical fail (cleartext/debuggable release) -> BLOCKED verdict.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: A-05 threat model, E2 session-security, E3 ch.13; feeds E9 evidence

## Example

Posture with cleartextTraffic=true -> CRITICAL finding, verdict BLOCKED.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_mobile_hardening_checker.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
