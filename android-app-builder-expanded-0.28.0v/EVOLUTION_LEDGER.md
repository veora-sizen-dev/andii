# Evolution Ledger — 0.21.0v

## Run 021 — 2026-12-22

- Baseline: verified 0.20.0v; focused inherited suite 10/10 passed and example release evidence was `READY`.
- Added: deterministic supply-chain policy evaluator, schema, policy/example fixtures, focused tests, capability registry, permission manifest, source evidence, and audit records.
- Measurable improvement: 0.20 accepted provenance links but had no executable SBOM/license policy; 0.21 evaluates two artifact-linked SBOM records and enforces allow/deny, digest-match, serial, SLSA-level, and attestation-status rules.
- Result: EVOLVED pending final package gates.
- Next: verify real SBOM content and attestations in authorized CI; do not treat static policy output as security certification.

## Run 022 — 2026-12-22

- Baseline: verified 0.21.0v; 16/16 focused tests passed.
- Added: independent verifier, signed artifact/SBOM/component fixture, five verification tests, documentation, source evidence, and audit records.
- Measurable improvement: 0.21 evaluated declarations; 0.22 recomputes actual bytes, verifies original ZIP components, binds component records to SBOM hashes, and verifies detached RSA/SHA-256 signatures.
- Defect discovered and fixed: component-record binding and trailing-signature-byte integrity were initially incomplete; regression tests now cover both.
- Result: EVOLVED; official package, clean extraction, 21/21 focused tests, ZIP integrity, and preservation gates passed.
- Next: verify real GitHub attestations and canonical SPDX/CycloneDX schemas in authorized CI.
