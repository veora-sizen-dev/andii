# Supply-chain source evidence — 0.21.0v

| Source | Retrieved | Relevant fact | Decision |
|---|---|---|---|
| GitHub Artifact Attestations — https://docs.github.com/en/actions/concepts/security/artifact-attestations | 2026-12-22 | Attestations can associate SBOMs and provenance; GitHub explicitly says they do not guarantee artifact security and consumers must define policy. | Inject policy boundary and attestation-status linkage; do not claim verification. |
| SPDX Specifications — https://spdx.dev/specifications/ | 2026-12-22 | SPDX is an international open standard (ISO/IEC 5962:2021); current listed document version is 3.0. | Accept `spdx-json` as a declared format and retain version as evidence. |
| CycloneDX 1.6 JSON Reference — https://cyclonedx.org/docs/1.6/ | 2026-12-22 | CycloneDX identifies `bomFormat`, `specVersion`, recommended UUID serial numbers, lifecycle metadata, and SPDX license identifiers/expressions. | Require CycloneDX serial format when policy enables it; validate declarations only. |
| SLSA Provenance v1.0 — https://slsa.dev/spec/v1.0/provenance | 2026-12-22 | Provenance has buildDefinition/runDetails, builder identity, resolved dependencies, and declared build levels; verification depends on the consumer policy. | Record minimum declared SLSA level but do not verify signatures or builder trust. |
| Local 0.20 gate and workspace donors | 2026-12-22 | Existing gate already separates platform evidence and artifact provenance; donor packages contain registries and validators but no necessary compatible runtime. | Reuse interfaces and standard-library style; discard new dependency/runtime injection. |

## License/maintenance decision

No third-party code was copied or executed. The new implementation is original project code using Python’s standard library. Official specifications are referenced, not embedded.
