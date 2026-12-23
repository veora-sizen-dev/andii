---
name: deep-link-universal-link
description: Use when defining deep links that must resolve identically on Android and iOS. Skill ID H-02 (Cross-platform & hybrid coordination). Integrates with: E2 typed-navigation/deep links, G-03 push payloads, E-01 deeplink checks.
---

# H-02 · deep-link-universal-link

## Purpose

Design and validate app links and Universal Links pairs with routing and fallbacks.

## Inputs / Outputs

**Inputs**
- `link spec JSON: routes, domains, path patterns, fallback URLs`

**Outputs**
- `Android App Links (assetlinks descriptor), iOS AASA JSON, route registry`

## Prerequisites

- Domains declared; patterns must be unambiguous across platforms

## Steps

1. Validate patterns (no overlaps, https only for app links)
2. Emit assetlinks.json + AASA (apple-app-site-association) contents
3. Emit shared route registry mapping pattern->screen per platform
4. Fallback rules for uninstalled/no-match cases

Run it (from the package root):

```bash
python3 skills/cross-platform/deep-link-universal-link/scripts/run.py --help
python3 skills/cross-platform/deep-link-universal-link/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Both platform files emitted; registry covers every pattern; overlaps BLOCKED.

## Failure modes

Overlapping patterns -> BLOCKED naming pair. http app-link domain -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E2 typed-navigation/deep links, G-03 push payloads, E-01 deeplink checks

## Example

Route /orders/{id} -> assetlinks + AASA + registry (android:OrderDetail, ios:OrderDetail).

## Test / dry-run

```bash
python3 -m pytest tests/skills/cross-platform/test_deep_link_universal_link.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
