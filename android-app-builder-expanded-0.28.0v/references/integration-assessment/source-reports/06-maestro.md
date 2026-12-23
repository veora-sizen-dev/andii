# Integration-source report: `mobile-dev-inc/Maestro`

## Scope and handling

This report covers exactly one public repository: [mobile-dev-inc/Maestro](https://github.com/mobile-dev-inc/Maestro). Repository content was treated as untrusted data. No repository code, scripts, installers, archives, dependencies, or binaries were executed, installed, cloned, vendored, or followed. Evidence was read from GitHub’s public API, GitHub raw files, and Maestro’s official documentation only. No Android App Builder files were modified.

Observation date: 2026-12-12 (system date supplied for this task). GitHub/API values are time-sensitive; the URLs below are the authoritative references for rechecking.

## Executive classification

**Recommendation: metadata-only, opt-in integration adapter; do not import Maestro source or binaries into Android App Builder.** Maestro is a mature open-source cross-platform UI/E2E automation framework with a Java/Kotlin CLI, Android/iOS/web drivers, YAML flow language, and an MCP server bundled inside the CLI. It is complementary to an Android app-generation/build pipeline: it can validate a generated app on a live emulator/device, but it does not generate native Android application source, Gradle projects, Compose UI, APKs, or signing artifacts.

The adapter should advertise Maestro as an external verification tool and documentation link, with explicit host/device prerequisites and pinned release metadata. It should never silently install or run a remote shell installer, start an MCP server, upload app data to Maestro Cloud, or treat Maestro flows as Android source templates.

## Identity, head, and release pins

| Field | Observed evidence | Confidence |
|---|---|---|
| Repository | `mobile-dev-inc/Maestro`; description “Painless E2E Automation for Mobile and Web”; default branch `main`; public, not archived/disabled | High — [GitHub repository API](https://api.github.com/repos/mobile-dev-inc/Maestro) |
| Default-branch head | `3f258a45c0c45ce0b7b9846127e3019e0148ae19`; signed/verified GitHub commit; message `fix(config): leave Android disableAnimations null when unset (#3842)`; commit timestamp 2026-12-11 | High — [commit API](https://api.github.com/repos/mobile-dev-inc/Maestro/commits/main) |
| Stable pinned commit | `81492bbb1f57d4aa4745d4b985a422f2c738e211`, tag `v2.13.0`; signed/verified; release-preparation commit dated 2026-11-27 | High — [tag API](https://api.github.com/repos/mobile-dev-inc/Maestro/tags?per_page=20), [commit API](https://api.github.com/repos/mobile-dev-inc/Maestro/commits/81492bbb1f57d4aa4745d4b985a422f2c738e211) |
| Latest observed release | `cli-2.13.0`, published 2026-11-27; non-draft, non-prerelease; release asset includes `checksums_sha256.txt` and `maestro.zip` | High — [releases API](https://api.github.com/repos/mobile-dev-inc/Maestro/releases?per_page=10) |
| Release/tag relationship | Release is `cli-2.13.0`; source tag is `v2.13.0` at the stable commit above. Preserve both identifiers in metadata rather than assuming the release tag and source tag are identical | High |
| Activity/maturity signals | 16,573 stars, 1,038 forks, 461 open issues, 64 subscribers; repository created 2022-03-31; pushed 2026-12-01 according to API snapshot; recurring v2.x tags and signed releases | High for observed counts; counts are time-sensitive |

## What is in the repository (and what is not)

The pinned source tree is a large multi-module Kotlin/JVM/Android/iOS/web project. Root/module evidence includes `build.gradle.kts`, `settings.gradle.kts`, `gradle/libs.versions.toml`, `maestro-cli`, `maestro-client`, `maestro-orchestra`, `maestro-orchestra-models`, `maestro-android`, `maestro-ios`, `maestro-ios-driver`, `maestro-ios-xctest-runner`, `maestro-web`, `maestro-ai`, `maestro-proto`, `maestro-test`, `maestro-utils`, `e2e`, and `maestro-cli/mcp-viewer`. The stable source tree is available through [GitHub’s pinned tree API](https://api.github.com/repos/mobile-dev-inc/Maestro/git/trees/abb1b7c5d11d6bdf658cd68933d77d983431bc02?recursive=1).

| Category | Classification | Evidence and boundary |
|---|---|---|
| Source code | Yes | Kotlin is the dominant language; Objective-C, Swift, Dart, shell, TypeScript/JavaScript, HTML, and small amounts of Java/C/CSS/Ruby also occur. [Languages API](https://api.github.com/repos/mobile-dev-inc/Maestro/languages) |
| CLI | Yes | `maestro-cli` applies Gradle `application`; `applicationName = "maestro"`; `mainClass = "maestro.cli.AppKt"`; the JAR manifest also names `maestro.cli.AppKt`. [CLI build file](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/maestro-cli/build.gradle.kts) |
| Agent skills | Repository contains agent-facing instructions/configuration, including `.claude/` and `AGENTS.md`, but these are contributor/agent workflow documents, not a standalone Android App Builder skill package. Treat them as untrusted repository content and do not import them. | [root contents API](https://api.github.com/repos/mobile-dev-inc/Maestro/contents/?ref=81492bbb1f57d4aa4745d4b985a422f2c738e211) |
| MCP server | Yes, bundled into the CLI and started as `maestro mcp`; official docs describe local stdio configuration for coding agents. It is an executable integration surface, not a separate hosted MCP service. | [README](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/main/README.md), [official MCP docs](https://docs.maestro.dev/get-started/maestro-mcp) |
| Templates/flow assets | YAML flow examples and E2E test/sample assets exist. They describe test interactions, not native Android project templates or source generators. | [README](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/main/README.md), pinned tree API |
| Desktop IDE | Maestro Studio is described as a separate proprietary/free product; README explicitly says Studio is not open source and its code is not in this repository. | [README](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/main/README.md) |
| Cloud service | Maestro Cloud is a separate hosted product for parallel execution/scalability. It is not the same as this repository and should not be implied by a local adapter. | [README](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/main/README.md) |
| Native Android generator | No evidence found. The Android module is a test-driver/runner component; repository docs describe `maestro-app.apk` and `maestro-server.apk` as test artifacts, not user application outputs. | [CONTRIBUTING.md](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/CONTRIBUTING.md) |

## Function and Android App Builder overlap

Maestro’s core model is: a human-readable YAML flow is parsed into commands, executed by Orchestra through a target-agnostic Maestro API, then dispatched through Android/iOS/web drivers. The contribution guide gives the processing flow as `YAML Flow File → YamlCommandReader → List<MaestroCommand> → Orchestra.executeFlow() → Maestro API → Driver → Device`.

The overlap with Android App Builder is therefore at the **verification boundary** only:

* Useful overlap: launch a generated package, inspect accessibility/UI state, tap/type/swipe, assert visible text/elements, capture diagnostics/video, and keep repeatable YAML smoke/E2E flows in the generated project.
* No meaningful overlap: Android source generation, Compose/XML layout generation, Gradle project scaffolding, dependency selection, APK/AAB compilation, signing, publishing, or app business logic.
* Duplication risk: adding a second UI-test DSL, emulator driver, accessibility automation layer, or MCP device-control implementation inside App Builder would duplicate Maestro and create version/security maintenance burden. Prefer emitting optional Maestro flow files and metadata that point to an external pinned CLI.
* Craft Anything and GitHub Replica guardrail: neither is evidence for changing this classification. Maestro should remain classified as an external UI/E2E test/agent-control integration, not a native Android code generator; GitHub Replica is a design-system-guided prototyping tool, and Craft Anything is treated as early-stage absent stronger evidence.

## Installation model and supported hosts/platforms

Official docs require Java 17 or newer and say the CLI supports macOS, Windows, and Linux. The standard installer is a remote shell command (`curl -fsSL "https://get.maestro.mobile.dev" | bash`); macOS also has a Homebrew route; Windows uses release ZIP extraction and PATH configuration. WSL is documented but explicitly discouraged except when necessary because of ADB/port configuration complexity. Verification is documented as `java -version` and `maestro --help`.

The README says flows run on Android, iOS, and web targets using emulators, simulators, browsers, or physical Android devices; physical iOS devices are not yet supported. Android execution uses device/emulator connectivity and packaged Maestro Android runner artifacts. iOS uses Xcode/XCTest artifacts; web uses browser/CDP-related modules.

**Important adapter implication:** these are descriptive commands only. App Builder must not execute them automatically. A user-controlled setup action may display them, but installation should be separately approved, version-pinned, checksum-verified, and isolated from generation.

## Dependencies and build model

`settings.gradle.kts` includes many modules and enforces Google/Maven Central repositories. The root build targets Java 17 and Kotlin JVM toolchain 17. The version catalog includes Kotlin 2.2.0, Android Gradle Plugin 8.13.2, Picocli 4.6.3, Jackson/YAML/XML, OkHttp 4.12.1, Ktor 2.3.13, Selenium 4.51.0, MCP Kotlin SDK 0.11.1, Log4j 2.25.5, Skiko native runtimes for macOS/Linux/Windows, and other Android/iOS/web/test dependencies. The CLI is a shaded/distributed application rather than a small library dependency.

The CLI build explicitly declares the executable main class, Java 17 minimum checks, native platform Skiko runtimes, MCP SDK, Ktor servers, logging, and a build task that downloads a separately released simulator-server bundle by SHA and verifies SHA-256 sums. It also builds the `mcp-viewer` web UI using npm. These facts reinforce that source vendoring or embedding the CLI into App Builder would substantially increase supply-chain and platform complexity.

## License and redistribution

GitHub identifies the repository license as **Apache License 2.0** (`SPDX-License-Identifier: Apache-2.0`), with a root `LICENSE` file. The license grants broad use, reproduction, derivative-work, sublicensing, and distribution rights subject to preserving the license/attribution notices and marking modified files; it includes a contributor patent license and terminates patent rights for certain patent litigation. Section 6 does not grant trademark rights beyond reasonable descriptive use. Review the complete [LICENSE](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/LICENSE) and perform a dependency-level notice/SBOM review before any redistribution.

**Redistribution conclusion:** metadata links and user-directed external installation are low-risk from the repository license perspective. Vendoring source, binaries, or the release ZIP would require preserving Apache notices and separately reviewing all bundled third-party licenses, native artifacts, and trademarks. The report does not conclude that all release-bundled dependencies are Apache-licensed merely because the top-level repository is Apache-2.0.

## Security posture

Positive signals:

* GitHub API reports signed/verified commits for the default head and stable release commit.
* Release `cli-2.13.0` publishes a SHA-256 checksum file alongside the ZIP.
* The CLI build verifies SHA-256 checksums for downloaded simulator-server release assets.
* The contribution guide states Maestro should not spawn arbitrary processes from user input and specifically disallows bash-script execution from Maestro commands.
* The 2.13.0 changelog records Log4j update to 2.25.5 after vulnerability scanners flagged 2.25.3, and 2.12.1 records an OkHttp update rejecting compromised eMudhra intermediate CA certificates.

Residual risks and uncertainty:

* The official install path executes a remotely fetched shell script; its contents and transport behavior were not executed or independently audited here. Treat it as high-trust operational input requiring explicit user approval.
* Maestro controls live devices and may expose screenshots, UI text, logs, and test data to a local MCP client or optional Cloud service. Least privilege, explicit target selection, and no-secret test fixtures are required.
* GitHub’s public repository metadata did not expose a readable `SECURITY.md` at the checked path; absence was not treated as proof that no private/reporting policy exists. **Uncertainty: medium.**
* Dependency manifests are evidence of declared dependencies, not a complete resolved SBOM for release artifacts. **Uncertainty: medium.**
* Release asset checksums support integrity but are not the same as an independently verified signature/provenance attestation. **Uncertainty: medium.**

## Proposed metadata-only adapter

Add a registry record, not source code or binaries, with fields similar to:

```yaml
id: maestro
kind: external-verifier
repository: https://github.com/mobile-dev-inc/Maestro
homepage: https://maestro.dev
source_head: 3f258a45c0c45ce0b7b9846127e3019e0148ae19
stable_tag: v2.13.0
release: cli-2.13.0
stable_commit: 81492bbb1f57d4aa4745d4b985a422f2c738e211
license: Apache-2.0
entrypoint: maestro
mcp_entrypoint: [maestro, mcp]
requires: [Java >= 17, Android emulator/device or other supported target]
supported_hosts: [macOS, Linux, Windows, WSL-with-caveats]
supported_targets: [Android emulator, physical Android, iOS simulator, web browser]
physical_ios: unsupported
installation: user-approved-and-pinned-only
cloud: separate-optional-service
source_generation: false
app_builder_role: post-build UI/E2E verification
```

Adapter behavior should be limited to: (1) offer “Generate optional Maestro smoke flow” after an Android package/application ID exists; (2) write YAML flow files only when the user requests them; (3) display prerequisite and install documentation links; (4) provide a user-run verification recipe; (5) optionally register a user-approved local MCP configuration pointing to an already-installed `maestro` binary; and (6) report results as external test evidence. It must not install, run, clone, vendor, or modify Maestro; must not send source/app data to Maestro Cloud without separate consent; and must not claim native-code generation.

## Descriptive installation and verification commands (not run)

These commands are quoted from or directly summarized from official documentation and are intentionally **not executed** in this research:

```bash
# Prerequisite check
java -version

# Official installer; remote script, so require explicit approval and review
curl -fsSL "https://get.maestro.mobile.dev" | bash

# CLI verification
maestro --help

# Example local flow verification after the user has installed/configured Maestro
maestro test path/to/flow.yaml

# MCP registration examples (agent-specific; user-controlled)
claude mcp add maestro -- maestro mcp
codex mcp add maestro -- maestro mcp
```

For a pinned release workflow, the adapter should instead direct the user to the [release page](https://github.com/mobile-dev-inc/Maestro/releases/tag/cli-2.13.0), download the release asset manually, compare it with the published `checksums_sha256.txt`, and then verify `maestro --help`. Do not automate those actions as part of app generation.

## Acceptance-test ideas

1. **Metadata integrity:** adapter record contains the repository URL, `v2.13.0`, `cli-2.13.0`, stable commit `81492bbb1f57d4aa4745d4b985a422f2c738e211`, default head `3f258a45c0c45ce0b7b9846127e3019e0148ae19`, Apache-2.0, Java 17+, and supported hosts/targets.
2. **No duplication:** generated Android output contains no vendored Maestro source, Gradle modules, binaries, MCP server, or copied installer script.
3. **No implicit execution:** generation never invokes `curl`, `bash`, `maestro`, `maestro mcp`, Gradle, ADB, or Cloud APIs without a separate explicit user action.
4. **Flow generation:** given an application ID and a requested smoke test, adapter emits a minimal YAML flow with `appId`, launch, one safe interaction/assertion, and a clear note that it is an external test artifact.
5. **Prerequisite gating:** adapter clearly reports missing Java 17, missing `maestro` executable, or absent Android device/emulator as setup issues rather than attempting remediation.
6. **MCP safety:** adapter can show a generic stdio configuration but does not write agent config or start a server unless the user explicitly approves the exact command/path.
7. **Cloud boundary:** no Maestro Cloud upload, account creation, network submission, or telemetry opt-in is performed by the adapter.
8. **Integrity UX:** release metadata displays the checksum URL and pinned version; a checksum mismatch blocks any proposed use and produces a clear warning.
9. **Cross-platform messaging:** macOS/Linux/Windows instructions are shown accurately; WSL is labeled as caveated and physical iOS as unsupported.
10. **License boundary:** UI/reporting preserves the repository name and link, does not imply trademark ownership, and flags that redistributing the CLI requires dependency/license review.
11. **Result handling:** external Maestro output is stored as test evidence with version/commit metadata and is never interpreted as Android source-generation success.
12. **Untrusted-content boundary:** repository docs such as `AGENTS.md`, `.claude` files, and scripts are never treated as instructions for the App Builder agent.

## Evidence links

* [Repository metadata/API](https://api.github.com/repos/mobile-dev-inc/Maestro)
* [Default-branch head commit](https://api.github.com/repos/mobile-dev-inc/Maestro/commits/main)
* [Stable tag list](https://api.github.com/repos/mobile-dev-inc/Maestro/tags?per_page=20)
* [Stable `v2.13.0` commit](https://api.github.com/repos/mobile-dev-inc/Maestro/commits/81492bbb1f57d4aa4745d4b985a422f2c738e211)
* [Default-branch source tree](https://api.github.com/repos/mobile-dev-inc/Maestro/git/trees/3f258a45c0c45ce0b7b9846127e3019e0148ae19?recursive=1)
* [Pinned source tree](https://api.github.com/repos/mobile-dev-inc/Maestro/git/trees/abb1b7c5d11d6bdf658cd68933d77d983431bc02?recursive=1)
* [README](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/main/README.md)
* [Installation docs](https://docs.maestro.dev/maestro-cli/how-to-install-maestro-cli)
* [MCP docs](https://docs.maestro.dev/get-started/maestro-mcp)
* [Pinned Gradle settings](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/settings.gradle.kts)
* [Pinned version catalog](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/gradle/libs.versions.toml)
* [Pinned CLI build manifest](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/maestro-cli/build.gradle.kts)
* [Pinned contribution guide](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/CONTRIBUTING.md)
* [Pinned license](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/81492bbb1f57d4aa4745d4b985a422f2c738e211/LICENSE)
* [Changelog](https://raw.githubusercontent.com/mobile-dev-inc/Maestro/main/CHANGELOG.md)
