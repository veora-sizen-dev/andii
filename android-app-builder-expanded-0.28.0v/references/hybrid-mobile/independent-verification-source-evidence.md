# Independent verification source evidence — 0.22.0v

- GitHub CLI `gh attestation verify`: https://cli.github.com/manual/gh_attestation_verify — requires an artifact and repository/owner scope; can verify offline bundles; checks actor identity and predicate type; JSON output can feed policy; signed certificate and verified timestamps are the non-workflow-controlled portions.
- SPDX specification repository: https://github.com/spdx/spdx-spec — publishes the canonical SPDX 3 JSON schema at `https://spdx.org/schema/3.0/spdx-json-schema.json`; structural validation is distinct from semantic/legal review.
- CycloneDX CLI: https://github.com/CycloneDX/cyclonedx-cli — provides BOM `validate`, file `sign`, and file `verify` commands; supports RSA PKCS#1 SHA-256 detached file signatures.
- OpenSSL dgst: https://docs.openssl.org/3.0/man1/openssl-dgst/ — documents `-verify` with a public key and `-signature`; verification returns `Verified OK` or `Verification Failure`.

No third-party code was copied. The package implementation uses Python standard library plus a bounded argv-only OpenSSL subprocess for local signature verification.
