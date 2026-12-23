# Independent technical verification — 0.22.0v

Run after the 0.21 policy gate:

```bash
python3 scripts/hybrid_mobile/independent_verifier.py \
  templates/hybrid-mobile/independent-verification.example.json \
  --base-dir . \
  --output /tmp/independent-verification.json
```

The verifier recomputes the artifact and SBOM SHA-256 values from actual files, parses the CycloneDX document, checks each declared component against an actual ZIP member and its SHA-256, checks the component set, and invokes a bounded local `openssl dgst -sha256 -verify` operation for the detached RSA signature. It therefore verifies bytes and a signature mathematically, while keeping trust in the supplied public key as a separate limitation.

This is stronger than evaluating a vendor-provided status string, but it is not a complete supply-chain trust decision. GitHub’s `gh attestation verify` additionally checks actor identity, predicate type, repository/workflow scope, and Sigstore-related evidence; run it separately for GitHub attestations. The verifier does not contact GitHub, inspect certificates, validate transparency logs, resolve licenses, scan vulnerabilities, or build Android/iOS artifacts.
