# Acceptance Rubric — 0.22.0v

- PASS: clean fixture returns READY; artifact/SBOM/component/signature/key tampering returns BLOCKED; inherited 0.21 tests pass; final package extracts and preserves inherited members.
- UNVERIFIED: public-key trust, GitHub/Sigstore identity and transparency, canonical external SBOM schema validators, licenses, vulnerabilities, platform builds, device/store/production evidence.
- BLOCK: any digest mismatch accepted, component mismatch accepted, invalid signature accepted, unsafe path accepted, private key packaged, undeclared inherited change, or missing fixture/test.
