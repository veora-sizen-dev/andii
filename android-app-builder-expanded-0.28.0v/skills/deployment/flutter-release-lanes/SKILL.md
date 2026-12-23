---
name: flutter-release-lanes
description: Use when releasing Flutter apps via fastlane lanes for AAB/IPA outputs. Skill ID P-24-27 (Deployment). Integrates with: Flutter arm of F-01 store-release-lanes over P-24-12 outputs.
---

# P-24-27 · flutter-release-lanes

## Purpose

Generate fastlane lanes for Flutter builds (AAB/IPA), symbol upload, and store submission gates.

## Inputs / Outputs

**Inputs**
- `app_name, flavors[], tracks[]`

**Outputs**
- `fastlane/Fastfile + lanes-manifest.json`

## Prerequisites

- Flutter project from P-24-01; signing per F-02

## Steps

1. Validate flavors/tracks
2. Emit lanes: build_aab, build_ipa, internal_test, submit
3. Wire symbol upload and compliance gate (P-24-05)
4. Write manifest

Run it (from the package root):

```bash
python3 skills/deployment/flutter-release-lanes/scripts/run.py --help
python3 skills/deployment/flutter-release-lanes/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Every flavor has build+test lanes; submit lane gated on compliance READY.

## Failure modes

No flavors -> BLOCKED. Flavor without track -> NEEDS_WORK.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Flutter arm of F-01 store-release-lanes over P-24-12 outputs. Language/framework packs: languages/dart. Overlap check: F-01 lanes assume Gradle/Xcode outputs; Flutter outputs differ..

## Example

flavors[dev,prod] tracks[internal] -> Fastfile with 4 lanes READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_flutter_release_lanes.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
This skill never replaces its integration targets — it wraps, generates inputs for, or consumes outputs from them.
