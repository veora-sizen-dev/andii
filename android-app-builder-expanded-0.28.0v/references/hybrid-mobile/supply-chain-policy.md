# Supply-chain policy gate — 0.21.0v

Use this gate after the 0.20 release-evidence gate when a project needs deterministic SBOM, license, and provenance policy checks. Run:

```bash
python3 scripts/hybrid_mobile/supply_chain_policy.py check \
  templates/hybrid-mobile/supply-chain.example.json \
  templates/hybrid-mobile/supply-chain.policy.json \
  --output /tmp/supply-chain-report.json
```

The bundle extends the 0.20 release-evidence shape with `supply_chain.sboms`. Each SBOM is linked to one release artifact and records its format, version, SHA-256, licenses, serial number where required, SLSA build level, and artifact attestation reference. The policy supplies allowed SBOM formats, an explicit license allowlist/denylist, a minimum declared SLSA level, and optional artifact/SBOM digest matching.

`READY` means the declarations satisfy this static policy. `NEEDS_WORK` means required evidence is absent. `BLOCKED` means malformed, contradictory, disallowed, or failed evidence was supplied. This evaluator does not parse SBOM component contents, verify signatures, resolve license texts, inspect artifact bytes, run builds, contact GitHub, or prove vulnerability absence. SPDX is an ISO/IEC 5962:2021 international standard; CycloneDX 1.6 defines BOM metadata, serial-number, lifecycle, and license structures; GitHub states attestations link provenance but do not guarantee artifact security.
