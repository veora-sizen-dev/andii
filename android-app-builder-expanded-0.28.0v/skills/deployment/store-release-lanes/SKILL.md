---
name: store-release-lanes
description: Use when preparing store submissions for Android/iOS (dry-run by default; live needs credentials). Skill ID F-01 (Deployment & release). Integrates with: E9 evidence gate (precondition), C-04 bundles, F-02 signing, E-03 privacy.
---

# F-01 · store-release-lanes

## Purpose

Provide fastlane lanes for Play Console and App Store Connect: build, metadata, phased rollout.

## Inputs / Outputs

**Inputs**
- `release spec JSON: platforms, tracks, version/build, rollout %`

**Outputs**
- `fastlane/ tree (Fastfile, Appfile, Playfile/Appfile per platform), lane plan report`

## Prerequisites

- --dry-run default; live needs fastlane + store API credentials via env (never in repo)

## Steps

1. Validate spec (version/build present, rollout 0-100)
2. Generate Fastfile lanes: android beta/internal, ios beta/testflight, metadata push
3. Dry-run: print lane commands + required env var NAMES (no values)
4. Refuse to embed secret values in generated files

Run it (from the package root):

```bash
python3 skills/deployment/store-release-lanes/scripts/run.py --help
python3 skills/deployment/store-release-lanes/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Lanes generated for selected platforms; env requirements listed by name; dry-run is default.

## Failure modes

Missing version -> BLOCKED. Secret-looking value in spec -> BLOCKED 'move to env'.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E9 evidence gate (precondition), C-04 bundles, F-02 signing, E-03 privacy

## Example

Spec android internal 10% -> Fastfile with 'beta' lane; plan lists PLAY_API_KEY env name only.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_store_release_lanes.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
