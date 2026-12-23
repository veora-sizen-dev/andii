---
name: artifact-packager
description: Use when preparing release artifacts plus their evidence bundle for the E9/E10/E11 gates. Skill ID C-04 (Build & code generation). Integrates with: E9 release_evidence_gate.py, E10 supply_chain_policy.py, E11 independent_verifier.py; F-02 signing.
---

# C-04 · artifact-packager

## Purpose

Assemble signed-ready AAB/IPA bundles with SBOM, checksums, and a provenance manifest.

## Inputs / Outputs

**Inputs**
- `artifact files (AAB/IPA/zip), SBOM.json, metadata JSON (version, platform, kind)`

**Outputs**
- `bundle dir: artifacts + sbom.json + checksums.sha256 + provenance.json`

## Prerequisites

- Artifacts must exist; signing itself is F-02 (this skill packages, never signs with real keys)

## Steps

1. Verify each artifact exists; compute SHA-256
2. Copy + checksum; validate SBOM parses as JSON with components
3. Emit provenance.json matching E9 schema fields (platform/kind/path/sha256)
4. Refuse private key material in bundle (scan filenames/content markers)

Run it (from the package root):

```bash
python3 skills/build/artifact-packager/scripts/run.py --help
python3 skills/build/artifact-packager/scripts/run.py <input.json> --output-dir <out-dir>
```

## Success criteria

Bundle complete; checksums verify; provenance matches E9/E11 expectations; no keys included.

## Failure modes

Missing artifact/SBOM -> BLOCKED. Private-key marker found -> BLOCKED (never packaged).

Exit codes: `0` = READY/PASS, `2` = NEEDS_WORK, `1` = BLOCKED. Live-tool absences are reported as
`unverified-live` BLOCKED results — never as passes. Dry-run/fixture mode is fully offline.

## Dependencies

Integrates: E9 release_evidence_gate.py, E10 supply_chain_policy.py, E11 independent_verifier.py; F-02 signing

## Example

app-release.aab + sbom.json -> bundle/ with checksums.sha256 and provenance.json (android/aab/sha256).

## Test / dry-run

```bash
python3 -m pytest tests/skills/build/test_artifact_packager.py -q
```

The test exercises the happy path plus at least one negative control (tampered/invalid input must
BLOCK) and, for runners, the `--dry-run` plan path. Fixtures live in the test file; no network,
device, store, or credential is required.

## Integration

See Dependencies above. Cross-skill flow: `skills/INDEX.md`; machine-readable graph:
`references/skill-dependency-map.json`. This skill never replaces its integration targets — it
wraps, generates inputs for, or consumes outputs from them.
