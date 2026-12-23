# Integration assessment evidence index

## Scope

This assessment covers six external repositories and is limited to source assessment and integration metadata. Repository contents were inspected through official GitHub metadata/API, source trees, READMEs, releases/tags, commits, manifests, licenses, security files, installation documentation, host information, and executable entry-point declarations.

## Research-only boundary

| Control | Evidence | Status |
|---|---|---|
| Repository clone | No assessment repository was cloned into the Android App Builder package | Not performed |
| Installation | No upstream installer, package manager, SDK, CLI, or dependency installation was run | Not performed |
| Execution | No upstream source, shell/Python/Rust/Node script, binary, workflow, MCP server, CLI, or device automation was run | Not performed |
| Vendoring | No upstream source, binary, font, icon, archive, or dependency was copied into the package | Not performed |
| Android implementation | No Android frontend, backend, Gradle, manifest, source, resource, skill, or configuration was changed | Preserved |
| External side effects | No device connection, APK installation, model call, endpoint call, MCP registration, or cloud upload was performed | Not performed |
| Commands in registry | Installation and verification commands are descriptive examples only | Explicitly marked |

## Source reports

| ID | Source | Pinned evidence | Report |
|---|---|---|---|
| 01 | Craft Anything | `v0.7.0` / `147ae6fec8af767c5e90dc190794c2610431d52e` | `source-reports/01-craft-anything.md` |
| 02 | GitHub Replica | `hub-v2.0.0` / `4ad02d08c816e849adcab04ab3957c9c36fb9af0` | `source-reports/02-github-replica.md` |
| 03 | Android Skills | `v1.0.26` / `3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9` | `source-reports/03-android-skills.md` |
| 04 | Agent Skills Android | `v1.6.0` / `94fee9c5482b5d8df34699590b97b614539cb5dc`; observed head `68fd141eec5ad2029ae8393e510dbe46dea48c36` | `source-reports/04-agent-skills-android.md` |
| 05 | Google ARTEMIS | no tag/release / `351ca8422f7b5b54e80a9c1ce03a222e02415b6b` | `source-reports/05-google-artemis.md` |
| 06 | Maestro | `v2.13.0` / `81492bbb1f57d4aa4745d4b985a422f2c738e211` | `source-reports/06-maestro.md` |

## Deliverables

- `integration-registry.md` — source-backed synthesis, ranked plan, license-risk register, Mermaid dependency graph, 22 acceptance tests, and maintenance policy.
- `integration-registry.json` — normalized machine-readable registry preserving pins, URLs, licenses, capabilities, runtimes, hosts, overlaps, adapters, descriptive commands, and security controls.
- `evidence-index.md` — this boundary and evidence record.

## Verification limitations

The following were intentionally not tested in this phase: upstream builds, upstream unit/integration/device tests, release installers, package resolution, MCP protocol behavior, host plugin discovery, Android SDK/device behavior, model-provider quality, and endpoint security under deployment. These require a separate explicitly authorized and sandboxed execution phase. The current evidence supports metadata classification and integration planning only; it does not claim runtime compatibility.
