---
name: ios-privacy-storage-release
description: Use when checking iOS privacy manifest, Keychain protection classes, and TestFlight readiness. Skill ID X-06 (Deployment). Integrates with: iOS arm of P-24-05 store-compliance-checker and P-24-23 storage adapters; release via F-01 lanes.
---

# X-06 · ios-privacy-storage-release

## Purpose

Validate an iOS release bundle spec: PrivacyInfo.xcprivacy required-reason APIs, Keychain protection classes per secret, App Store Connect privacy answers, TestFlight checklist.

## Inputs / Outputs

**Inputs**
- `privacy{manifest_present,required_reason_apis[],api_reasons_declared}, keychain[{item,protection_class}], testflight{build_uploaded,whats_new,review_notes}`

**Outputs**
- `ios-release-report.json`

## Prerequisites

- Release candidate exists; references/ios/README.md read. Live upload needs macOS + App Store Connect access.

## Steps

1. Validate privacy manifest present with reasons for every required-reason API used
2. Require non-default protection class for secrets
3. Check TestFlight fields complete
4. Verdict from gaps

Run it (from the package root):

```bash
python3 skills/deployment/ios-privacy-storage-release/scripts/run.py --help
python3 skills/deployment/ios-privacy-storage-release/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

READY only when manifest, keychain classes, and TestFlight fields all pass.

## Failure modes

Secret on default protection class -> NEEDS_WORK. Missing manifest -> BLOCKED.

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

iOS arm of P-24-05 store-compliance-checker and P-24-23 storage adapters; release via F-01 lanes. Language/framework packs: languages/swift. Overlap check: P-24-05 is store-generic; iOS-specific manifest/Keychain/TestFlight checks are new (TestFlight count 0).. Sources: see `SOURCES.md` (verified 2026-12-23).

## Example

Manifest with UserDefaults reason CA92.1, secrets on whenUnlockedThisDeviceOnly -> READY.

## Test / dry-run

```bash
python3 -m pytest tests/skills/deployment/test_ios_privacy_storage_release.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`; evolution registry: `.evolution/capability-registry.json`.
Axis references: `references/ios/README.md`. This skill never replaces its integration targets —
it wraps, generates inputs for, or consumes outputs from them.
