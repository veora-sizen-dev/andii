# Cumulative Development Ledger

## Run 020 — 2026-12-22

- **Input:** verified `android-app-builder-expanded-0.19.0v.skill`, SHA-256 `03a825677874e36e8381133352143681ec156036c12c0290358c4cbbee7023ef`.
- **Shipped:** deterministic dual-platform release-evidence schema, read-only fail-closed gate, CI wiring template, example bundle, seven evaluation cases, focused unit tests, governance file, and ledger.
- **Evidence:** official Android App Bundle testing, Apple distribution, and GitHub artifact-attestation documentation reviewed; offline tests and package preservation checks run after assembly.
- **Decisions:** retain no new runtime dependency; require shared/Android/iOS category separation; require artifact SHA-256; treat provenance as distinct from security and store approval.
- **Risks:** Android/Xcode builds, signing, device tests, attestation verification, store submission, and production readiness remain unverified in this sandbox.

## Next five priorities

1. Run the gate against real Android and iOS CI evidence bundles.
2. Verify artifact attestations with the authorized GitHub CLI in the target repository.
3. Add disposable shared-contract, Android, and iOS fixture runs without mixing evidence.
4. Add SBOM/license evidence and policy thresholds to the release bundle.
5. Perform authorized macOS/device/store validation and record results separately.

## Run 021 — 2026-12-22

- **Input:** verified 0.20.0v working draft; baseline focused suite 10/10 passed.
- **Shipped:** executable supply-chain policy gate, schema, fixtures, tests, registry, evolution ledger, permissions, source evidence, and audit continuity.
- **Evidence:** official GitHub attestations, SPDX, CycloneDX, and SLSA sources reviewed; 16/16 focused tests passed; example policy result `READY`.
- **Unverified:** actual SBOM contents, license text resolution, signature/attestation verification, artifact bytes, builds, devices, stores, and production security.

## Next five priorities

1. Verify real SPDX/CycloneDX SBOM documents against pinned schemas in isolated CI.
2. Verify GitHub attestations with authorized `gh attestation verify` and bind results to artifacts.
3. Add license notice/obligation reporting without silently interpreting legal obligations.
4. Run Android/iOS platform builds and attach immutable evidence records.
5. Add SBOM vulnerability scan evidence with explicit tool/version/provenance fields.

## Run 022 — 2026-12-22

- **Input:** verified 0.21.0v; baseline focused suite 16/16 passed.
- **Shipped:** independent artifact/SBOM/component/signature verifier, signed local fixture, five negative/positive tests, source evidence, permissions, registries, evaluations, and audit continuity.
- **Evidence:** final focused 0.22 suite 21/21 passed; clean fixture returned `READY`; package validators, compilation, JSON parsing, and private-key exclusion passed.
- **Decisions:** local OpenSSL is bounded, argv-only, offline, credential-free, and does not establish public-key trust; no GitHub connector or network verification was claimed.
- **Unverified:** GitHub actor/repository identity, Sigstore transparency, trust roots, canonical external schema validation, licenses, vulnerabilities, platform builds, devices, stores, and production readiness.

## Next five priorities

1. Package and clean-extract 0.22.0v, then rerun the focused suite from the extraction.
2. Compare every 0.21 archive member byte-for-byte, allowing only declared continuity updates.
3. Add authorized GitHub attestation verification and bind its identity/predicate evidence to the artifact.
4. Add pinned SPDX/CycloneDX schema validation and license-obligation reporting.
5. Run Android/iOS builds, device/store checks, and vulnerability scans with immutable evidence.
