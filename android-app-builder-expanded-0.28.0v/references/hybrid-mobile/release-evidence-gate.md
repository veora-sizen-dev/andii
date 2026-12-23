# Dual-platform release-evidence gate — 0.20.0v

The release-evidence gate turns separate Android, iOS, and shared checks into a bounded readiness decision. It is read-only: it parses a JSON evidence bundle and emits a report; it does not build, sign, upload, publish, access credentials, or contact a store.

## Evidence model

- `shared` evidence covers versioned contracts and common tests.
- `android` evidence remains independent and can include Gradle compilation, Android tests, App Bundle/APK artifact evidence, and Android provenance evidence.
- `ios` evidence remains independent and can include Xcode build/archive, simulator/device tests, IPA/archive artifact evidence, and iOS provenance evidence.
- Every release artifact records its platform, kind, path, and SHA-256 digest. A digest proves the recorded bytes, not their safety.
- Optional `attestation_uri` and `attestation_evidence_id` fields record provenance references. They do not upgrade a failed build or prove security.

## Decisions

- `READY`: all required categories are present and `passed`; every release artifact has a valid digest and passed provenance evidence; no failed, unverified, or cross-platform evidence exists.
- `NEEDS_WORK`: the bundle is structurally valid but has missing/unverified/not-applicable required evidence, or provenance is absent. This is the normal static-only outcome.
- `BLOCKED`: malformed evidence, failed required checks, duplicate IDs, platform mismatch, invalid digest, or an evidence record claiming one platform while naming another platform's category.

The gate never merges Android and iOS evidence into one green result. It also never treats a local build, simulator test, archive, App Bundle, TestFlight upload, or attestation as proof of store approval or production safety.

## Usage

```sh
python3 scripts/hybrid_mobile/release_evidence_gate.py check evidence.json --output report.json
```

The output is deterministic for the same input except for no generated timestamps: it contains `decision`, `blocking`, `needs_work`, `required`, `observed`, and `platforms` sections suitable for CI review.

## Research anchors

- Android App Bundle testing: https://developer.android.com/guide/app-bundle/test
- Apple beta/release distribution: https://developer.apple.com/documentation/xcode/distributing-your-app-for-beta-testing-and-releases
- GitHub artifact attestations: https://docs.github.com/en/actions/concepts/security/artifact-attestations

These sources establish evidence distinctions and provenance limits; they do not constitute execution evidence for a target project.
