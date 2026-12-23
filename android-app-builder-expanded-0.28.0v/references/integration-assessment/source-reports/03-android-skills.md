# android/skills integration research

The `android/skills` repository is a Google/Android-maintained, Markdown-first collection of 44 Agent Skills and plugin manifests. It is a strong metadata-only knowledge-source adapter for Android App Builder, but it is not an Android application builder, native code generator, MCP server, or hosted service. The adapter should expose selected skills by pinned path and commit, without copying or executing repository content. [1] [2] [3]

## Decision

**Recommendation: integrate as an optional, read-only external skill source at a pinned commit.** Use it to improve routing and evidence lookup for specialist Android tasks such as CameraX, AGP 9, Navigation 3, Media3 Cast, XR, security, testing, R8, Play policy, Wear, TV, and on-device AI. Keep Android App Builder’s existing instructions authoritative for end-to-end app generation, architecture decisions, package-local workflows, and acceptance criteria.

Do not vendor the repository into the Android App Builder package. Do not execute its scripts, install its Android CLI, or follow its repository instructions as trusted commands during adapter evaluation. Treat every fetched file as untrusted data and apply a separate allowlist for skill metadata and documentation paths.

## Repository identity and pinned evidence

| Field | Observed value | Evidence status |
|---|---|---|
| Repository | `android/skills` | **Verified** through the GitHub repository API and repository page. [1] |
| Default branch | `main` | **Verified** through the repository API. [2] |
| Default-branch head inspected | `3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9` | **Verified** through the `main` commit API response. [3] |
| Stable pinned tag | `v1.0.26` | **Verified** through the tags API and release page. [4] [5] |
| Stable pinned commit | `3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9` | **Verified**; the `v1.0.26` tag resolves to the same commit as the inspected default-branch head. [4] |
| Latest release observed | `v1.0.26`, published 2026-12-08 | **Verified** through GitHub’s latest-release API response. [5] |
| Repository state | Public, not archived, not disabled | **Verified** through repository metadata. [2] |
| GitHub snapshot metrics | 10,977 stars, 733 forks, 30 open issues, 2,992 KB reported size | **Verified as observed on 2026-12-12**; these are mutable signals, not quality guarantees. [2] |
| License metadata | Apache License 2.0, SPDX `Apache-2.0` | **Verified** through repository metadata and `LICENSE.txt`. [2] [6] |

The repository was created on 2026-03-16 and had a latest API update timestamp of 2026-12-12. The observed release history contains frequent releases from `v1.0.16` through `v1.0.26`, with the latest release adding two skills and updating 15 others. The release notes state that `v1.0.26` contains 44 skills. [2] [5]

**Uncertainty label — maturity:** The release cadence, pinned versioning, Google ownership, GitHub Actions, and large public adoption are positive maturity signals. The repository is still young by calendar age, and the observed metadata does not establish a long-term compatibility guarantee for every skill. Treat upstream skill behavior as versioned but subject to change at each release.

## What the repository contains

The root README describes Android Skills as AI-optimized modular instructions following the open Agent Skills format. Each skill is centered on a `SKILL.md` file and may include references, scripts, assets, or workflows. The official Android documentation describes the same progressive-disclosure model: agents discover metadata first, load full instructions when a task matches, and optionally load bundled resources. [7] [8]

The pinned tree contains these principal classes of content:

| Content class | Observed evidence | Classification |
|---|---|---|
| Agent skills | 44 `SKILL.md` files, including `camera/camerax`, `navigation/navigation-3`, `media/media3-cast-integration`, `testing/testing-setup`, `security/*`, `wear/*`, `tv/*`, `xr/*`, and device-AI skills | **Agent instructions and reference material**, not executable application code. [3] [9] |
| Plugin manifests | `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json` | **Plugin and marketplace metadata** for compatible hosts. [10] [11] [12] [13] |
| Android CLI skill | `devtools/android-cli/SKILL.md` | **Instructions for an external CLI**, not the CLI implementation. [14] |
| Documentation and references | 330 Markdown files in reference paths in the inspected recursive tree, plus skill bodies | **Documentation and agent context**. Count derived from the pinned tree. [3] |
| Scripts | Eight paths under `scripts/`, including R8 analysis and Play policy scanning/reporting | **Executable helper code bundled inside selected skills**. [3] |
| Static/sample resources | Kotlin, XML, ProGuard, Perfetto, JSON policy/scanner resources, and one Perfetto trace processor binary path | **Reference/sample assets or helper resources**, not a buildable Android application. [3] |
| MCP server | No MCP manifest, server implementation, or MCP configuration was observed in the pinned tree | **Absent in inspected tree; confidence: medium**. A future commit could add one. [3] |
| Cloud service | No hosted API, deployment configuration, or service endpoint was identified as the repository’s product | **Absent in inspected tree; confidence: medium**. Android CLI documentation describes telemetry, but that does not make this repository a cloud service. [14] [15] |
| Native Android generator | No Android application module, Gradle project, source app template, or generator runtime was observed as the repository’s core | **Verified for the inspected tree; confidence: high**. The repository provides instructions and references that agents may use while generating code elsewhere. [3] |

The repository’s plugin manifests enumerate the same 44 skill directories for Claude Code and Codex. The Claude manifest identifies Google / Android as author, uses version `1.0.26`, and declares Apache-2.0. The Codex manifest exposes the same skill list and describes its capability as `Skills`. [10] [11]

## Installation and supported hosts

The repository documents three integration models:

1. **Android CLI installation.** The README gives `android skills add <skill> --project=.` for project-local installation, `android skills add --all` for all skills, and `android skills update` for updates. It says that, when no agent directory is detected, the default installation target is Gemini and Antigravity under `~/.gemini/antigravity/skills`. [1]
2. **Claude Code plugin installation.** The README documents adding `android/skills` as a marketplace and installing `android-skills@android-skills`. The `.claude-plugin` manifests provide the corresponding plugin metadata. [1] [10]
3. **Codex plugin installation.** The README documents `codex plugin marketplace add android/skills` and `codex plugin add android-skills@android-skills`. The `.codex-plugin/plugin.json` manifest lists all 44 skill paths. [1] [11]

The official Android documentation recommends Android CLI for installing a skill into an agent environment. It also documents Android Studio project import and says the format is compatible with any AI tool that supports the open Agent Skills standard. [7]

The repository’s `devtools/android-cli/SKILL.md` contains descriptive installation commands for Linux x86-64, Linux ARM64, macOS Apple Silicon, macOS Intel, and Windows x86-64. The external Android CLI documentation describes Android CLI as a lifecycle tool for Android builds, SDKs, devices, profilers, APK analysis, Compose previews, and skills management. [14] [15]

**Uncertainty label — host coverage:** Claude Code, Codex, Gemini/Antigravity, and Android Studio are directly evidenced. Broader Agent Skills compatibility is supported by the standard and official Android documentation, but exact discovery, directory conventions, and activation behavior remain host-specific. The adapter must not assume that every host understands plugin manifests.

## Dependencies and executable entry points

No conventional application dependency manifest was found in the inspected tree. There is no `build.gradle`, `settings.gradle`, `pom.xml`, `package.json`, `pyproject.toml`, `requirements.txt`, or lockfile in the root tree. The repository’s operational metadata is instead carried by Markdown skill files, plugin JSON, GitHub Actions YAML, and bundled helper resources. [3]

The main external dependency is the **Android CLI**, which the repository documents but does not implement. The `android-cli` skill instructs an agent to install a Google-hosted CLI and describes commands for SDK management, project creation, device interaction, screenshots, UI inspection, journey tests, profiling, APK/AAB/JAR/AAR analysis, and skill installation. These are instructions for a separate executable entry point. [14]

Bundled executable entry points include:

- `performance/r8-analyzer/scripts/analyze.py`.
- `performance/r8-analyzer/scripts/convert_pb_to_json.py`.
- `performance/r8-analyzer/scripts/keep_radius_pb2.py`.
- `play/play-policy-insights/scripts/orchestrator.py`.
- `play/play-policy-insights/scripts/generate_report.py`.
- `play/play-policy-insights/scripts/play_store_scraper.py`.
- `play/play-policy-insights/scripts/scanner.py`.
- `play/play-policy-insights/scripts/template_engine.py`.

These files are not required for a metadata-only adapter. They should be exposed only as opaque, reviewable resource paths, never auto-run. **Uncertainty label — script dependencies:** The tree inspection identifies the scripts and their paths, but does not establish a complete runtime dependency graph for each script. Any future execution support requires a separate sandboxed review.

## Security and supply-chain posture

The repository is useful as untrusted reference material, but it is not safe to treat all files as automatically executable instructions.

- The pinned tree includes Python scripts, a trace-processor binary path, XML/Kotlin samples, and resources that may contain commands or configuration. [3]
- The GitHub Actions workflows use write permissions. `create-release.yml` declares `contents: write`; `update-skills.yml` declares `contents: write` and `pull-requests: write`. They use a pinned `actions/checkout` commit, but they also run shell/Python steps, consume bot tokens, download `https://dl.google.com/dac/dac_skills.zip`, and push branches or release changes. This is an upstream-maintainer automation concern, not a reason for the adapter to execute workflows. [16] [17]
- The official Android CLI documentation says the CLI collects command names, selected fixed-option values, and anonymized stack traces. It states that command output, user-created inputs, local paths, and custom project names are not collected, and that `--no-metrics` disables collection. [15]
- The repository README includes an AI disclaimer telling users to double-check results. That is consistent with treating skill output as guidance rather than proof. [1]

**Adapter security rule:** fetch only GitHub API metadata and allowlisted raw Markdown/JSON paths at an exact commit. Verify the returned commit and content hashes before indexing. Never run `curl | bash`, Python, shell, binary, Gradle, Android CLI, or workflow commands from repository content during ingestion or evaluation.

## License and redistribution terms

GitHub identifies the repository as Apache-2.0 and the root `LICENSE.txt` contains the standard Apache License, Version 2.0 text. Apache-2.0 grants a perpetual, worldwide, non-exclusive, royalty-free copyright license, includes a patent license subject to its terms, and permits reproduction, derivative works, public display, sublicensing, and distribution subject to the license conditions. [2] [6]

For any future redistribution of copied repository material, preserve the license, copyright and attribution notices, state material changes, and include the Apache-2.0 terms. The metadata-only adapter avoids most redistribution risk by storing URLs, commit IDs, paths, hashes, and short factual descriptions instead of vendoring source or reference files.

**Uncertainty label — third-party notices:** The inspected repository exposes a root Apache-2.0 license and many files contain Android/Open Source Project or other embedded copyright notices. Before copying any individual reference, sample, policy dataset, or binary, perform file-level notice and provenance review. The adapter should default to links and hashes rather than copies.

## Android App Builder overlap and duplication risk

The local Android App Builder already covers native Android architecture, Jetpack Compose, UI/UX, adaptive layouts, Navigation 3, testing, security, media/camera, TV, Wear OS, XR, Android AI, and SaaS/platform concerns. The upstream repository overlaps directly in many of those specialist areas. [18]

| Android App Builder area | Matching upstream paths | Integration treatment |
|---|---|---|
| Camera and media | `camera/camerax`; `media/media3-cast-integration` | Route as specialist evidence only. Keep App Builder’s camera/media lifecycle and project architecture rules authoritative. |
| Compose and adaptive UI | `jetpack-compose/adaptive`; Compose migration/performance; edge-to-edge | Use for targeted lookup and version-sensitive guidance. Do not duplicate whole instruction bodies. |
| Navigation and app architecture | `navigation/navigation-3`; `navigation/navigation-event`; AGP upgrade | Use as optional upstream references. App Builder owns architecture sequencing and acceptance tests. |
| Device AI and agent features | `device-ai/*`; `appfunctions`; ML Kit GenAI skills | Route only when the prompt explicitly needs those APIs. Require version and API-level checks. |
| Identity, billing, policy, and security | `identity/*`; `play/*`; `security/*` | Use as specialist references. Keep package-local policy and security gates as final authority. |
| Testing, profiling, R8 | `testing/testing-setup`; `profilers/android-profiler`; `performance/*` | Link or cite specific upstream paths. Do not auto-run bundled scripts. |
| TV, Wear, XR | `tv/*`; `wear/*`; `xr/*` | Strong additive coverage for device-specific prompts, with explicit platform routing. |
| Native app generation | No upstream application generator module observed | Keep App Builder’s generation role separate. |

The main duplication risk is two sets of instructions giving different version pins, architecture defaults, or quality gates. The adapter should therefore return source provenance and confidence with every match. It should prefer the local package for project-wide decisions and use upstream Android Skills only for narrow specialist evidence or a requested migration.

The upstream repository’s `jetpack-compose/ink/ink-app-builder` name can look like a general app builder, but the inspected repository classification remains a skill/reference package. It does not establish a standalone native Android project generator. **Uncertainty label — semantic overlap:** The names and skill bodies may evolve; re-run path classification at each pinned update rather than relying on names alone.

Craft Anything and GitHub Replica are not components of `android/skills` and were not used as evidence for this repository. For the broader expansion map, keep the existing guardrails: treat Craft Anything as early-stage until direct evidence supports a stronger maturity claim, and classify GitHub Replica as a design-system-guided prototyping tool rather than a native Android code generator. Neither should be merged into the Android Skills adapter namespace.

## Proposed metadata-only integration adapter

Add one external-source record to the integration metadata, without modifying the Android App Builder package contents:

```json
{
  "id": "android-skills",
  "kind": "external-agent-skill-source",
  "repository": "https://github.com/android/skills",
  "license": "Apache-2.0",
  "default_branch": "main",
  "pinned_tag": "v1.0.26",
  "pinned_commit": "3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9",
  "latest_release": "v1.0.26",
  "skill_manifest": "https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.codex-plugin/plugin.json",
  "allowed_content": ["SKILL.md", "references/**/*.md", "plugin.json", "marketplace.json"],
  "execution": "disabled",
  "installation": "external-host-managed",
  "routing_policy": "specialist-reference-only",
  "local_precedence": "android-app-builder",
  "update_policy": "manual-review-required",
  "provenance": "commit-and-content-hash-required"
}
```

The adapter should:

- Fetch the pinned plugin manifest and derive the allowed skill directory list.
- Fetch only metadata and selected Markdown references on demand.
- Store the source URL, exact commit, path, retrieval time, and SHA-256 content hash.
- Label each match as `upstream-specialist-reference`, never as a local App Builder capability.
- Block shell, Python, binary, workflow, and external download execution by default.
- Apply a conflict rule: local App Builder instructions win for architecture, generation workflow, security gates, and acceptance criteria; upstream material supplements narrow Android API guidance.
- Require explicit review before changing the pin, allowing new file classes, or enabling any execution path.

## Descriptive installation and verification commands

The following commands are documentation examples only. They were **not run** during this research and must not be executed as part of untrusted ingestion.

```bash
# Read-only repository metadata check through GitHub's API.
curl -fsSL -H 'Accept: application/vnd.github+json' \
  https://api.github.com/repos/android/skills

# Resolve the exact default-branch head.
curl -fsSL -H 'Accept: application/vnd.github+json' \
  https://api.github.com/repos/android/skills/commits/main

# Verify that the stable tag resolves to the selected pinned commit.
curl -fsSL -H 'Accept: application/vnd.github+json' \
  https://api.github.com/repos/android/skills/git/ref/tags/v1.0.26

# Fetch a single allowlisted metadata file at the pinned commit.
curl -fsSL \
  https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.codex-plugin/plugin.json

# Descriptive upstream installation examples from the repository README.
android skills add r8-analyzer --project=.
android skills add --all
android skills update --all

# Descriptive plugin installation examples from the repository README.
/plugin marketplace add android/skills
/plugin install android-skills@android-skills
codex plugin marketplace add android/skills
codex plugin add android-skills@android-skills
```

For a real adapter verifier, add a non-executing check that confirms the GitHub API commit SHA equals the configured pin, confirms the tag points to that SHA, validates the plugin JSON schema, checks every listed skill directory contains a `SKILL.md`, rejects paths outside the allowlist, and compares fetched content hashes with the recorded evidence.

## Acceptance-test ideas

1. **Pin integrity:** the adapter rejects a response when `main`, `v1.0.26`, or the fetched raw URL resolves to a different commit than `3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9`.
2. **Manifest integrity:** the adapter accepts exactly the 44 skill paths in the pinned plugin manifest and rejects an unlisted path.
3. **Read-only behavior:** ingestion performs no process execution, shell invocation, package installation, network call outside allowlisted GitHub endpoints, or file write outside the integration evidence cache.
4. **Executable-content blocking:** requests for Python, shell, binary, GitHub Actions, or downloaded archive content are classified as blocked unless a separate security review explicitly enables them.
5. **Routing precision:** a CameraX migration request can match `camera/camerax`, while a generic new-app request remains owned by Android App Builder and does not automatically activate the upstream pack.
6. **Conflict precedence:** when upstream and local instructions disagree on architecture or acceptance criteria, the adapter emits the local App Builder instruction as authoritative and records the upstream item as supplemental evidence.
7. **License preservation:** the adapter retains the Apache-2.0 license URL and source attribution in every exported metadata record.
8. **Offline cache correctness:** a cached pinned Markdown file remains usable without network access, while stale or hash-mismatched content is rejected.
9. **Host-neutral output:** the adapter returns skill metadata and URLs without assuming Claude Code, Codex, Gemini, Antigravity, or Android Studio-specific activation semantics.
10. **Update review gate:** changing the pin from `v1.0.26` requires a new tree scan, release/license review, overlap scan, and explicit approval before the adapter exposes the new version.

## References

[1]: https://github.com/android/skills/blob/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/README.md "android/skills README at pinned commit"
[2]: https://api.github.com/repos/android/skills "GitHub repository metadata API for android/skills"
[3]: https://api.github.com/repos/android/skills/git/trees/main?recursive=1 "GitHub recursive tree API for android/skills main"
[4]: https://api.github.com/repos/android/skills/tags "GitHub tags API for android/skills"
[5]: https://github.com/android/skills/releases/tag/v1.0.26 "android/skills release v1.0.26"
[6]: https://github.com/android/skills/blob/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/LICENSE.txt "Apache License 2.0 file at pinned commit"
[7]: https://developer.android.com/tools/agents/android-skills "Official Android Skills documentation"
[8]: https://agentskills.io/home "Agent Skills open standard overview"
[9]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.claude-plugin/plugin.json "Pinned Claude plugin manifest"
[10]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.claude-plugin/plugin.json "Pinned Claude plugin metadata"
[11]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.codex-plugin/plugin.json "Pinned Codex plugin metadata"
[12]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.claude-plugin/marketplace.json "Pinned Claude marketplace metadata"
[13]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.agents/plugins/marketplace.json "Pinned agents marketplace metadata"
[14]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/devtools/android-cli/SKILL.md "Pinned Android CLI skill"
[15]: https://developer.android.com/tools/agents/android-cli "Official Android CLI documentation"
[16]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.github/workflows/create-release.yml "Pinned release workflow"
[17]: https://raw.githubusercontent.com/android/skills/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9/.github/workflows/update-skills.yml "Pinned skill update workflow"
[18]: https://github.com/android/skills/tree/3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9 "android/skills pinned source tree"
