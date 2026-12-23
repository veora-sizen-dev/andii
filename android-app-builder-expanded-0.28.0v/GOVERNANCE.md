# Governance — Android App Builder 0.20.0v

## Authority

The GitHub repository and its verified package artifact are the source of truth for versioned skill contents. `SKILL.md` is the routing entry point; domain references define implementation guidance; scripts and tests provide executable offline evidence; audit files define claims and preservation boundaries.

## Change policy

- Additive changes are preferred.
- Historical ADRs, schemas, and evidence records are not rewritten; superseding files receive new versioned names.
- Android and iOS evidence must remain separate.
- No credentials, signing keys, provider keys, or tenant data belong in the package.
- Static/offline evidence must never be described as a live build, device, store, security, or production result.
- New dependencies require a compatibility, license, security, and rollback decision before adoption.

## 0.20 release-evidence gate

`references/hybrid-mobile/release-evidence-schema.json` and `scripts/hybrid_mobile/release_evidence_gate.py` are the machine-readable contract and deterministic validator. The validator is read-only and fail-closed: malformed or failed required evidence blocks, incomplete evidence needs work, and only complete platform-separated evidence can be reported ready.

## Review ownership

Architecture: hybrid-mobile playbook. Security/provenance: release-evidence gate and source evidence. Test evidence: `tests/hybrid_mobile/` and `evals/hybrid-mobile/`. Release decision: maintainer review of the generated report plus target-platform evidence.

## 0.21 supply-chain policy gate

`CAPABILITY_REGISTRY.md` is the routing inventory; `PERMISSIONS.md` is the least-privilege manifest; `scripts/hybrid_mobile/supply_chain_policy.py` is the read-only evaluator. It accepts declared SPDX/CycloneDX evidence and policy constraints, but never upgrades declarations into security, legal, or production claims.

## 0.22 independent verification

The 0.22 verifier is the first gate that checks actual local bytes and cryptographic signature validity instead of trusting status declarations. Public-key trust, certificate identity, transparency logs, and GitHub attestation policy remain separate review gates.

