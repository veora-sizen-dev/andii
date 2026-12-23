# Acceptance Rubric — 0.20.0v

## Pass criteria

- The package is a valid ZIP and every inherited 0.19 member is byte-for-byte preserved except the five declared continuity files.
- The release-evidence gate is read-only, deterministic, and emits exactly `READY`, `NEEDS_WORK`, or `BLOCKED` according to the schema.
- Shared, Android, and iOS evidence cannot substitute for one another.
- Failed or malformed required evidence blocks; missing or unverified evidence needs work.
- Artifact digests are exactly 64 hexadecimal SHA-256 characters and provenance remains a separate claim.
- Focused tests, JSON parsing, hybrid contract validation, syntax checks, and available pack validators pass.

## Unverified by design

Android Gradle builds, iOS Xcode/macOS builds, device/UI execution, signing, attestation verification against GitHub, store upload/review, SBOM/license policy execution, load/security testing, and production operations are not run by this skill-package validation.

## Block conditions

Any missing inherited member, undeclared changed inherited member, malformed JSON/schema, failing focused test, unsafe gate behavior, embedded secret, or unexpected archive member is a release failure requiring correction before publication.
