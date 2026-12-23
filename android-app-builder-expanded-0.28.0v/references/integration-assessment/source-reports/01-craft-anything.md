# Craft Anything repository integration report

**Repository:** [storytold/craft-anything](https://github.com/storytold/craft-anything)  
**Research date:** 2026-12-12  
**Scope:** Public GitHub repository only. Repository files were treated as untrusted data. No repository content was executed, installed, cloned, vendored, or followed as instructions.

## Decision

Craft Anything is a plausible **optional design-research and prototyping companion** for Android App Builder, but it is not an Android code-generation dependency. The repository is a pure-Rust desktop application, CLI, WebAssembly/browser application, and MCP server for inspecting software and asking a coding agent to build a separate project. The repository’s own README labels it **early alpha**. Android App Builder should not embed its source, invoke its binaries automatically, or claim native Android generation based on this repository.

Recommended treatment: add a metadata-only catalog entry that links to the pinned GitHub release and describes an opt-in external workflow. Keep generation, Android project scaffolding, Gradle configuration, Compose/XML output, emulator/device testing, signing, and Play policy checks in Android App Builder.

## Identity and revision pins

| Field | Observed evidence | Confidence |
|---|---|---|
| Canonical repository | `https://github.com/storytold/craft-anything` | High |
| Repository API | `https://api.github.com/repos/storytold/craft-anything` | High |
| Default branch | `main` | High |
| Current default-branch head observed | `46ed8278a5bfaaf09c818c95bcdfd01e856014b2` | High for the API response captured on 2026-12-12 |
| Stable pinned snapshot | Tag `v0.7.0`, commit `147ae6fec8af767c5e90dc190794c2610431d52e` | High |
| Stable release | `v0.7.0`, published 2026-12-08, non-draft, non-prerelease | High |
| Newer prerelease | `v0.7.0-nightly.20261210.48497353607.1.gc4412fce8bde`, commit `c4412fce8bdec458df093e0e1fcd2a2090105159` | High |
| Repository age signal | API says created 2026-10-31 and pushed 2026-12-12 | High |
| Repository state | Public, not archived, Rust primary language, issues and pull requests enabled | High |
| GitHub scale signal | API reports 48,639 stars, 9,609 forks, 562 open issues at capture time | High, but popularity is not production maturity |

The stable pin is used for reproducible discussion because it is an immutable commit behind a named release. The moving default head is recorded separately because it was materially newer than `v0.7.0` during this review. The `main` tree endpoint and the exact head-commit tree should not be substituted for one another without checking the returned tree SHA; the exact head commit identifies tree `edc864e29a55e7ca15cded758920faf716a43fa7`, while the stable tag identifies tree `2a5078f141ba26cb8633487449bc52502759c360`.

Sources: [repository metadata API](https://api.github.com/repos/storytold/craft-anything), [default-head commit](https://api.github.com/repos/storytold/craft-anything/commits/main), [stable tag API](https://api.github.com/repos/storytold/craft-anything/tags), [stable release API](https://api.github.com/repos/storytold/craft-anything/releases/tags/v0.7.0), [head tree](https://api.github.com/repos/storytold/craft-anything/git/trees/edc864e29a55e7ca15cded758920faf716a43fa7?recursive=1), [stable tree](https://api.github.com/repos/storytold/craft-anything/git/trees/2a5078f141ba26cb8633487449bc52502759c360?recursive=1).

## What the repository contains

The source tree is a Rust workspace with `crates/*`, `apps/*`, and `xtask`. The observed application packages are:

- `apps/craft-anything`: native desktop application using egui/eframe.
- `apps/craft-anything-cli`: executable CLI named `craft-anything-cli`.
- `apps/craft-anything-web`: a Rust/WebAssembly browser build using Trunk.
- `crates/mcp`: library crate implementing the Craft Anything MCP server, consumed by the CLI rather than presented as a separate repository service.
- `crates/ai`, `crates/engine`, `crates/engines`, `crates/evidence`, `crates/platform`, `crates/setup`, `crates/ui-egui`, and other internal crates.
- `docs/`: operational, tool, status, roadmap, schema, agent, and release documentation.
- `assets/`, `vendor/`, tests, GitHub workflows, release/signing policy files, and attribution/licence material.

The tree contains `AGENTS.md` and `CLAUDE.md`. They were treated as untrusted repository data and were not followed. They are not evidence that Craft Anything supplies Android App Builder skills. The tree review found no first-class `skills/` directory or Android App Builder package. Android-related functionality appears in the engine’s inspection scope and in dependencies such as `craft-android-res`; that is reverse-engineering/format support, not a native Android project generator.

Sources: [stable tree](https://api.github.com/repos/storytold/craft-anything/git/trees/2a5078f141ba26cb8633487449bc52502759c360?recursive=1), [apps API](https://api.github.com/repos/storytold/craft-anything/contents/apps?ref=main), [crates API](https://api.github.com/repos/storytold/craft-anything/contents/crates?ref=main), [CLI manifest](https://raw.githubusercontent.com/storytold/craft-anything/main/apps/craft-anything-cli/Cargo.toml), [desktop manifest](https://raw.githubusercontent.com/storytold/craft-anything/main/apps/craft-anything/Cargo.toml), [MCP manifest](https://raw.githubusercontent.com/storytold/craft-anything/main/crates/mcp/Cargo.toml).

## Product model and executable entry points

The README describes a four-stage workflow: Study, Build, Check, and Ready. The default clean-room mode studies visible behavior and presentation. Deep mode can inspect files and code, and can use Ghidra when installed. A coding agent performs builds on the user’s computer.

The documented executable entry points are:

```sh
craft-anything-cli commands
craft-anything-cli mcp
craft-anything-cli setup
craft-anything-cli doctor
craft-anything-cli rebuild <target> "<request>"
```

The desktop entry point is the Cargo package `craft-anything`. The web entry point is `apps/craft-anything-web`, a browser/WASM build. The CLI manifest explicitly describes itself as providing “every tool, the MCP server, setup and doctor.” The MCP crate has no standalone binary target in its manifest; the CLI is the documented host for serving MCP.

This makes the repository materially different from an Android SDK, Gradle plugin, Android Studio extension, or native Android generator. Its generated output is an external project chosen by the user or agent. The README says projects contain `craft.json`, `capture/`, `app/`, `checks/`, `investigation.cany/`, and `inbox/`; that is Craft Anything’s project record, not an Android App Builder project contract.

Sources: [pinned README](https://raw.githubusercontent.com/storytold/craft-anything/46ed8278a5bfaaf09c818c95bcdfd01e856014b2/README.md), [CLI manifest](https://raw.githubusercontent.com/storytold/craft-anything/main/apps/craft-anything-cli/Cargo.toml), [CLI source path in stable tree](https://api.github.com/repos/storytold/craft-anything/git/trees/2a5078f141ba26cb8633487449bc52502759c360?recursive=1), [MCP manifest](https://raw.githubusercontent.com/storytold/craft-anything/main/crates/mcp/Cargo.toml).

## Hosts, platforms, and cloud boundaries

The README advertises desktop releases for Windows, macOS, Linux, and FreeBSD, plus a WebAssembly/browser build. The workspace uses Rust 2024 and requires Rust 1.97 or newer according to `Cargo.toml` and the README. Linux desktop builds require native GUI libraries. The README also says Flatpak cannot start a browser on the user’s computer, which limits website study in that packaging mode.

The system is primarily local software. It runs the user’s installed coding agents and uses the user’s own sign-ins. The README names Claude Code as the first-supported builder and documents adapters or ACP paths for Copilot, Grok, Kimi, Codex, Gemini CLI, Qwen Code, opencode, goose, Hermes, Maki, and Devin. It also names remote AI providers and local OpenAI-compatible servers for analysis. Optional image/model generation uses the user’s own fal.ai key. These are integrations and user-owned credentials, not an Android App Builder-hosted Craft Anything service.

The README’s “managed tier” is listed as next, not as a current service. No hosted API or SaaS endpoint was identified in the inspected repository metadata and documentation. **Uncertainty label: medium** for external service availability because repository documentation can change and this review did not inspect non-repository product websites.

Sources: [pinned README platform and AI sections](https://raw.githubusercontent.com/storytold/craft-anything/46ed8278a5bfaaf09c818c95bcdfd01e856014b2/README.md), [workspace manifest](https://raw.githubusercontent.com/storytold/craft-anything/main/Cargo.toml), [docs index API](https://api.github.com/repos/storytold/craft-anything/contents/docs?ref=46ed8278a5bfaaf09c818c95bcdfd01e856014b2).

## Maturity and security posture

The README explicitly labels the project **early alpha**. It says the desktop app, CLI, MCP server, website workflow, and some game rebuild paths work today; other agents, API-key builds, app/game behavior checks, and some engine tools are partial or not run live. Public installers exist, but the README says they remain alpha.

Positive maturity signals include a stable `v0.7.0` release, frequent nightly tags, CI and release workflows, a Cargo lockfile, tests for CLI, plugins, rebuild choices, and live rebuild paths, a published SECURITY.md, Dependabot configuration, SonarCloud workflow, signed release policy files, and GitHub community health at 75%. The default-head commit and stable tag were both API-reported as cryptographically verified.

Security risks are material. The repository says it reads hostile files and runs other programs. Deep mode permits code/file inspection and a coding agent can act with the user’s permissions. The README warns that installing project dependencies runs package/build scripts. Clean-room mode is a policy boundary, not an operating-system sandbox. The security policy asks for private vulnerability reports and lists crash/hang, unintended code execution, agent path escape, secret leakage, and plugin escape as reportable classes. It says fixes go into the latest release.

The workspace forbids unsafe Rust in its own crates, but that does not make external target files, coding agents, dependency install scripts, MCP plugins, or generated projects safe. The GitHub Dependabot alerts endpoint did not return inspectable content in this review. **Uncertainty label: medium** for current dependency-alert status.

Sources: [pinned README status and warning](https://raw.githubusercontent.com/storytold/craft-anything/46ed8278a5bfaaf09c818c95bcdfd01e856014b2/README.md), [SECURITY.md](https://raw.githubusercontent.com/storytold/craft-anything/main/SECURITY.md), [Cargo manifest](https://raw.githubusercontent.com/storytold/craft-anything/main/Cargo.toml), [community profile API](https://api.github.com/repos/storytold/craft-anything/community/profile), [default-head commit verification](https://api.github.com/repos/storytold/craft-anything/commits/main), [stable commit verification](https://api.github.com/repos/storytold/craft-anything/commits/147ae6fec8af767c5e90dc190794c2610431d52e).

## Licence and redistribution

The workspace metadata and repository files state `MIT OR Apache-2.0`. Both `LICENSE-MIT` and `LICENSE-APACHE` are present. The Apache option requires retaining the licence, notices, attribution notices, and prominent modified-file notices for modified files; the MIT option requires retaining the copyright and permission notices. `NOTICE` adds third-party attribution obligations and identifies fonts, Lucide icons, egui default fonts, and ICU material. `ATTRIBUTION.md` records per-file and dependency attribution. The ArtCraft name, wordmark, logos, and app icon are trademarks or otherwise outside the open-source licence under the repository’s brand terms.

A metadata-only adapter that links to GitHub and does not copy source, binaries, icons, fonts, or brand assets has low redistribution exposure. If Android App Builder later redistributes Craft Anything binaries or vendored code, it must ship the applicable MIT/Apache texts, NOTICE, attribution bundle, third-party licences, and avoid implying trademark rights. **Uncertainty label: medium** for the complete dependency licence set because the repository points to release licence bundles and external `craft-libs` repositories that were outside this one-repository scope.

Sources: [workspace licence metadata](https://raw.githubusercontent.com/storytold/craft-anything/main/Cargo.toml), [MIT licence](https://raw.githubusercontent.com/storytold/craft-anything/main/LICENSE-MIT), [Apache licence](https://raw.githubusercontent.com/storytold/craft-anything/main/LICENSE-APACHE), [NOTICE](https://raw.githubusercontent.com/storytold/craft-anything/main/NOTICE), [ATTRIBUTION](https://raw.githubusercontent.com/storytold/craft-anything/main/ATTRIBUTION.md), [brand documentation tree](https://api.github.com/repos/storytold/craft-anything/contents/docs/brand?ref=46ed8278a5bfaaf09c818c95bcdfd01e856014b2).

## Dependency and installation model

`Cargo.toml` defines a large Rust workspace with local crates and many pinned Git dependencies from `storytold/craft-libs`. It vendors selected graphics dependencies through `[patch.crates-io]`. The CLI depends on the internal engine, engines, evidence, platform, MCP, AI, setup, serde, clap, ctrlc, and a Windows resource build dependency. The desktop app depends on the engine, platform, AI, setup, egui UI, nightly update support, eframe, logging, and native resource tooling.

The README’s source installation is descriptive only and was not run:

```sh
git clone https://github.com/storytold/craft-anything
cd craft-anything
cargo run --release -p craft-anything
cargo install --path apps/craft-anything-cli
craft-anything-cli doctor
```

For a reproducible source review, replace the moving branch with the stable commit:

```sh
git clone https://github.com/storytold/craft-anything
cd craft-anything
git checkout --detach 147ae6fec8af767c5e90dc190794c2610431d52e
cargo metadata --locked --no-deps
cargo build --locked --release -p craft-anything-cli
cargo run --locked --release -p craft-anything-cli -- doctor
```

These commands are **verification/install instructions only**. They were not executed for this report. They would execute third-party build scripts and create artifacts, so Android App Builder must never run them implicitly or on untrusted user targets.

## Android App Builder overlap and duplication risk

| Capability | Craft Anything | Android App Builder | Integration judgment |
|---|---|---|---|
| Visual/design study | Screenshots, visible behavior, evidence ledger, clean-room/deep inspection | App requirements and project design workflow | Complementary, but keep source-of-truth in App Builder |
| Prototype/rebuild | Coding agent builds an external project in requested stack | Native Android project generation and lifecycle | Craft Anything can be an opt-in upstream prototype/reference only |
| Android inspection | README lists Android among inspection domains; workspace references Android resource parsing | Native Android generation, build, test, release | Do not infer generator support from parser/inspection support |
| Native Android output | No observed Android Gradle/Compose/XML generator contract | Core product responsibility | No delegation or duplicated generator |
| Agent interface | CLI commands plus MCP tools | Existing Android App Builder agent/tooling | Link/document only; do not add a second general-purpose MCP runtime |
| Cloud service | User-run local app and external providers/agents | App Builder-managed services as applicable | No hosted Craft Anything dependency |
| Templates/assets | Docs, examples, UI assets, brand assets | Android templates and design system | Do not copy or vendor assets; link only |

The principal duplication risk is confusing “rebuild a phone app” and Android reverse-engineering support with “generate a production native Android application.” A second risk is adding Craft Anything’s broad CLI/MCP tool surface to Android App Builder when the App Builder already needs controlled, policy-aware Android-specific tools. A third risk is generated-project provenance: Craft Anything may inspect or reproduce targets, while Android App Builder must preserve user authorization, dependency provenance, and app-store compliance.

## Proposed metadata-only adapter

Add one catalog record outside this repository, without modifying the Android App Builder package and without copying Craft Anything content:

```json
{
  "id": "craft-anything",
  "kind": "external-prototyping-companion",
  "display_name": "Craft Anything",
  "repository_url": "https://github.com/storytold/craft-anything",
  "stable_ref": "v0.7.0",
  "stable_commit": "147ae6fec8af767c5e90dc190794c2610431d52e",
  "observed_head": "46ed8278a5bfaaf09c818c95bcdfd01e856014b2",
  "latest_stable_release": "v0.7.0",
  "license": "MIT OR Apache-2.0",
  "maturity": "early-alpha",
  "surfaces": ["desktop", "cli", "mcp", "wasm-web"],
  "native_android_generator": false,
  "integration_mode": "metadata-link-only",
  "default_action": "open-documentation",
  "requires_explicit_user_opt_in": true,
  "prohibited_actions": ["auto-install", "auto-run", "vendor-source", "copy-brand-assets", "delegate-native-android-generation"],
  "handoff_contract": {
    "input": ["authorized_reference_url_or_screenshots", "user_design_intent"],
    "output": ["human-reviewed prototype/reference notes", "optional external project path"],
    "android_builder_owns": ["Gradle", "Compose-or-XML source", "manifest", "tests", "emulator/device validation", "signing", "Play policy checks"]
  }
}
```

The adapter should show the stable release, exact commit, license label, early-alpha warning, supported host summary, and links to the README, release, SECURITY.md, and licence files. It should offer “Open repository” or “Copy descriptive verification commands,” not silently install or execute anything. Any imported screenshots, project files, or generated code must remain user-provided inputs and pass Android App Builder’s existing trust, licence, and provenance checks.

## Acceptance-test ideas

1. **Metadata integrity:** the catalog record displays the exact repository URL, stable tag, stable commit, license, early-alpha maturity, and observed head without fetching executable content.
2. **No package mutation:** adding or refreshing the record produces no changes inside the Android App Builder package and no vendored Craft Anything files.
3. **No implicit execution:** opening the integration card never invokes `git`, `cargo`, `craft-anything`, an MCP server, a shell, or an external coding agent.
4. **Explicit opt-in:** any future “verify externally” action requires a user confirmation that build scripts and target-project commands can execute on the user’s machine.
5. **Android boundary:** the UI and adapter state that Craft Anything is not a native Android code generator and that Android App Builder owns Gradle, Compose/XML, manifest, testing, signing, and release output.
6. **License boundary:** the adapter links to `LICENSE-MIT`, `LICENSE-APACHE`, `NOTICE`, and `ATTRIBUTION.md`; it does not copy logos, fonts, icons, or brand artwork.
7. **Revision drift:** a refresh detects that `main` has moved beyond the recorded head and presents the change as metadata only. It does not silently change the stable pin.
8. **MCP isolation:** no Craft Anything MCP server is registered automatically. If a user manually configures one, the integration records it as an external process with explicit permissions and no Android App Builder secrets.
9. **Untrusted handoff:** imported Craft Anything project output is treated as untrusted source and cannot trigger dependency installation, build execution, or file writes without the existing Android App Builder approval flow.
10. **Offline behavior:** with network access disabled, the metadata card still renders the last-known pinned metadata and clearly identifies its capture date.
11. **Reproducibility:** the displayed descriptive verification commands use the stable commit rather than `main` and are labeled “not run.”
12. **Release distinction:** the UI distinguishes stable `v0.7.0` from the newer nightly prerelease and never presents the nightly as the recommended production pin.

## Sources

- [Repository](https://github.com/storytold/craft-anything)
- [Repository metadata API](https://api.github.com/repos/storytold/craft-anything)
- [Default-head commit API](https://api.github.com/repos/storytold/craft-anything/commits/main)
- [Tags API](https://api.github.com/repos/storytold/craft-anything/tags)
- [Stable release API](https://api.github.com/repos/storytold/craft-anything/releases/tags/v0.7.0)
- [Stable commit](https://api.github.com/repos/storytold/craft-anything/commit/147ae6fec8af767c5e90dc190794c2610431d52e)
- [Exact head tree](https://api.github.com/repos/storytold/craft-anything/git/trees/edc864e29a55e7ca15cded758920faf716a43fa7?recursive=1)
- [Stable tree](https://api.github.com/repos/storytold/craft-anything/git/trees/2a5078f141ba26cb8633487449bc52502759c360?recursive=1)
- [Pinned README](https://raw.githubusercontent.com/storytold/craft-anything/46ed8278a5bfaaf09c818c95bcdfd01e856014b2/README.md)
- [Workspace Cargo.toml](https://raw.githubusercontent.com/storytold/craft-anything/main/Cargo.toml)
- [CLI Cargo.toml](https://raw.githubusercontent.com/storytold/craft-anything/main/apps/craft-anything-cli/Cargo.toml)
- [Desktop Cargo.toml](https://raw.githubusercontent.com/storytold/craft-anything/main/apps/craft-anything/Cargo.toml)
- [MCP Cargo.toml](https://raw.githubusercontent.com/storytold/craft-anything/main/crates/mcp/Cargo.toml)
- [SECURITY.md](https://raw.githubusercontent.com/storytold/craft-anything/main/SECURITY.md)
- [LICENSE-MIT](https://raw.githubusercontent.com/storytold/craft-anything/main/LICENSE-MIT)
- [LICENSE-APACHE](https://raw.githubusercontent.com/storytold/craft-anything/main/LICENSE-APACHE)
- [NOTICE](https://raw.githubusercontent.com/storytold/craft-anything/main/NOTICE)
- [ATTRIBUTION.md](https://raw.githubusercontent.com/storytold/craft-anything/main/ATTRIBUTION.md)
- [Community profile API](https://api.github.com/repos/storytold/craft-anything/community/profile)
- [Documentation index API](https://api.github.com/repos/storytold/craft-anything/contents/docs?ref=46ed8278a5bfaaf09c818c95bcdfd01e856014b2)
