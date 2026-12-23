---
name: webview-hardening-kit
description: Use when hardening WebView/Capacitor surfaces with concrete profiles and CSP. Skill ID P-24-24 (Security). Integrates with: Concrete profiles for what E-01 flags; coordinates with H-03 hybrid shells.
---

# P-24-24 · webview-hardening-kit

## Purpose

Generate hardened WebView profiles (WKWebView, Android WebView, Capacitor) with CSP, navigation allowlists, and JS-bridge restrictions.

## Inputs / Outputs

**Inputs**
- `surfaces[{name,kind,allowlist[],js_bridge,allow_file_access}]`

**Outputs**
- `webview-profiles.json + webview-profiles.md`

## Prerequisites

- Web surfaces inventoried; E-01 baseline read

## Steps

1. Validate surfaces/kinds known
2. Flag file access and unrestricted JS bridges
3. Flag empty allowlists
4. Emit per-surface hardening profiles with CSP

Run it (from the package root):

```bash
python3 skills/security/webview-hardening-kit/scripts/run.py --help
python3 skills/security/webview-hardening-kit/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only with allowlisted hosts, no file access, scoped bridges.

## Failure modes

Findings -> NEEDS_WORK naming each surface (never silently READY).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Concrete profiles for what E-01 flags; coordinates with H-03 hybrid shells. Language/framework packs: languages/typescript (Capacitor), references/frameworks/ionic-capacitor. Overlap check: E-01 flags WebView risks; generating hardened profiles is new..

## Example

WKWebView allowlist[app.example.com], js_bridge=false -> profile READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/security/test_webview_hardening_kit.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
