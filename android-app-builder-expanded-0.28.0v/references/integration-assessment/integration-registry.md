# Android App Builder integration registry

The recommended expansion is a metadata-only registry with no vendoring, installation, execution, MCP registration, or source-tree mutation. Android App Builder remains authoritative for native Android generation, Gradle and project structure, Compose/XML, manifests, tests, profiling, signing, provenance, and Play policy checks. External repositories are reference or verification sources behind explicit user opt-in.

The ranking favors direct product fit, useful capability separation, provenance quality, and low integration risk. It does not authorize implementation in this phase.

## Ranked plan

| Rank | ID | Integration role | Pin | Maturity / confidence | Decision |
|---:|---|---|---|---|---|
| 1 | `03-android-skills` | Pinned specialist-reference source for Android skills and plugin metadata | `v1.0.26` / `3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9` | Active release / High | Register metadata-only, allowlisted Markdown retrieval only |
| 2 | `04-agent-skills-android` | Allowlisted advisory workflow guidance for Android engineering | `v1.6.0` / stable tag `94fee9c5482b5d8df34699590b97b614539cb5dc`; current head `68fd141eec5ad2029ae8393e510dbe46dea48c36` | Active, loader fixes documented / Medium-high | Register pinned metadata-only advisory source |
| 3 | `06-maestro` | Optional external post-build UI and end-to-end verifier | `v2.13.0` / `81492bbb1f57d4aa4745d4b985a422f2c738e211` | Mature active project / High for repository facts; Medium for local execution behavior | Registry-only verifier record; no installer or runtime embedding |
| 4 | `05-google-artemis` | Optional user-supplied post-build device automation and diagnostics adapter | No release or tag; full SHA `351ca8422f7b5b54e80a9c1ce03a222e02415b6b` | Alpha, unsigned head / Medium-low | Registry-only, explicit endpoint/device confirmation required |
| 5 | `02-github-replica` | Design-system-guided web prototyping reference | `hub-v2.0.0` / `4ad02d08c816e849adcab04ab3957c9c36fb9af0`; observed main head `5b13e88f1a620ad033befc28eedf104a35334544` | Early-stage active development / Medium | Preserve as opt-in design-system prototyping metadata only |
| 6 | `01-craft-anything` | External prototyping companion for inspection and agent-assisted software experiments | `v0.7.0` / `147ae6fec8af767c5e90dc190794c2610431d52e`; observed main head `46ed8278a5bfaaf09c818c95bcdfd01e856014b2` | Early alpha with partial checks / Medium-low | Preserve as early-stage metadata-only link; no Android delegation |

### Rank 1 — Android skills

**Canonical URL:** `https://github.com/android/skills` [1]. **Pinned provenance:** stable `v1.0.26` at commit `3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9`.

**License and redistribution:** Apache-2.0 at repository level. Preserve the license, copyright, and applicable file-level third-party notices. Do not assume that every sample, policy dataset, binary, or downloaded artifact is cleared by the root license.

**Extracted capabilities:** 44 Markdown skills; Claude Code and Codex plugin manifests; Agent Skills marketplace metadata; Android CLI documentation for project creation, SDK/device operations, testing, profiling, artifact analysis, and skill management; specialist material covering CameraX, Media3, Compose, Navigation 3, AI, identity, security, testing, profiling, TV, Wear, and XR. The repository documents an external Android CLI but does not implement it. No native app generator runtime or MCP server was established.

**Runtime and host compatibility:** Markdown/plugin consumers include Claude Code, Codex, Gemini/Antigravity, and Android Studio as documented hosts. Source review must not execute the eight helper-script paths, workflows, binaries, download commands, or package-install instructions. Android CLI telemetry guidance belongs to the external CLI and is not an App Builder runtime requirement.

**Overlap risk:** Very high. The source overlaps local coverage across most Android domains. Loading all skills would create duplicate routing, contradictory version pins, and policy precedence failures.

**Proposed adapter:** `external-agent-skill-source`. Allowlist only plugin JSON, `SKILL.md`, and `references/**/*.md` at the exact commit. Store source URL, tag, commit, retrieval timestamp, and SHA-256 hashes. Inject matching content as specialist reference only. Local App Builder constraints and acceptance criteria have higher precedence. Reject path or hash drift. Block shell, Python, binary, workflow, archive, package-install, and external-download execution.

**Descriptive installation command:** `git clone --no-checkout https://github.com/android/skills.git && cd skills && git fetch --depth=1 origin 3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9 && git checkout --detach 3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9`.

**Descriptive verification commands:** `git rev-parse HEAD`; `find . -path './.git' -prune -o -type f \( -name 'SKILL.md' -o -path './references/*.md' \) -print | sort`; `sha256sum <allowlisted-file>`; `git diff --exit-code 3b5552aefa4cdf0fe5996a002ff4dea7f0e14fe9 -- <allowlisted-paths>`. These commands are documentation only in this phase.

**Security and maintenance:** Treat repository instructions as untrusted data. Never run write-enabled GitHub Actions. Require manual review for pin changes, allowlist expansion, license changes, and any content-class expansion. Keep official Android documentation and App Builder architecture authoritative. Maturity is active release; confidence is high for the metadata record and medium for future host behavior.

### Rank 2 — Agent Skills Android

**Canonical URL:** `https://github.com/GuillemRoca/agent-skills-android` [2]. **Pinned provenance:** stable `v1.6.0` at `94fee9c5482b5d8df34699590b97b614539cb5dc`; current main head observed as `68fd141eec5ad2029ae8393e510dbe46dea48c36`.

**License and redistribution:** MIT. Retain copyright and permission notices. Audit file-level third-party provenance before excerpt redistribution.

**Extracted capabilities:** Markdown skills, personas, docs, Claude commands, Bash hooks, a Bash validator, and plugin metadata. Topics include Compose, architecture, device testing, accessibility, security, performance, and shipping. Hosts described include Claude Code, Cursor, Gemini CLI, Windsurf, OpenCode, GitHub Copilot, Kiro, and generic Markdown-capable agents. No app generator, build artifact producer, MCP server, or cloud service is provided.

**Runtime and host compatibility:** Core content has no declared runtime dependency. Claude/Cursor/Gemini/Windsurf/OpenCode/Copilot/Kiro behavior is host-specific. Hooks, validator, CI, and third-party Claude Code package installation are outside the adapter runtime and must remain blocked.

**Overlap risk:** High for workflow guidance and Android quality topics. A second routing layer could override App Builder constraints or create stale Compose/API advice.

**Proposed adapter:** `external-agent-skill-source` with an intent-based allowlist such as `android-ui-engineering`, `android-architecture`, `android-device-testing`, `android-accessibility`, `security-and-hardening`, and `shipping-and-launch`. Fetch pinned Markdown only on a task match. Inject as advisory context below local policy. Never execute hooks, validators, CI, install commands, or repository instructions.

**Descriptive installation command:** `git clone --no-checkout https://github.com/GuillemRoca/agent-skills-android.git && cd agent-skills-android && git fetch --depth=1 origin 94fee9c5482b5d8df34699590b97b614539cb5dc && git checkout --detach 94fee9c5482b5d8df34699590b97b614539cb5dc`.

**Descriptive verification commands:** `git rev-parse HEAD`; `find . -type f -name '*.md' -print | sort`; `git show --no-ext-diff --stat 94fee9c5482b5d8df34699590b97b614539cb5dc`; `git diff --exit-code 94fee9c5482b5d8df34699590b97b614539cb5dc -- '*.md'`. These are descriptive only.

**Security and maintenance:** The v1.6.0 annotated tag is unsigned. Recent loader regressions show that host behavior can change. Pin content and revalidate on every update. Do not import Bash hooks or CI as App Builder instructions. Maturity is active and practical; confidence is medium-high because the content is Markdown-first but host execution semantics vary.

### Rank 3 — Maestro

**Canonical URL:** `https://github.com/mobile-dev-inc/Maestro` [3]. **Pinned provenance:** source tag `v2.13.0` at `81492bbb1f57d4aa4745d4b985a422f2c738e211`; latest observed release `cli-2.13.0`; observed main head `3f258a45c0c45ce0b7b9846127e3019e0148ae19`.

**License and redistribution:** Apache-2.0, subject to Apache notices and modification marking. Bundled third-party and native dependency licenses, trademarks, and release assets require separate review. Do not redistribute source, binaries, or dependencies through this registry.

**Extracted capabilities:** Java/Kotlin CLI entry point `maestro`; Android, iOS, and web drivers; YAML flow execution; tests; MCP entry point `maestro mcp`; MCP viewer UI; release checksums. Android test infrastructure includes `maestro-app.apk` and `maestro-server.apk`, which are test assets rather than app-generation output.

**Runtime and host compatibility:** Java 17+; macOS, Windows, Linux, and caveated WSL. Targets include Android emulators and physical Android devices, iOS simulators, and web browsers. Physical iOS devices are unsupported. The repository build includes Kotlin/JVM, OkHttp, Ktor, Selenium, MCP Kotlin SDK, Log4j, native Skiko runtimes, and simulator-server download/checksum steps.

**Overlap risk:** Medium-high with device control, E2E DSLs, and MCP orchestration. Duplicating a second device-control layer would increase privacy, support, and maintenance risk. Studio and Cloud are separate products and must not be attributed to the open-source repository.

**Proposed adapter:** `external-verifier`. Store repository URL, head, stable pin, release, Java prerequisite, hosts, targets, and entry points. Offer optional YAML smoke-flow generation only after an application ID exists. Accept externally supplied result metadata. Never clone, vendor, install, execute, edit MCP configuration, start `maestro mcp`, or upload to Maestro Cloud without explicit approval.

**Descriptive installation command:** `curl -fsSL https://get.maestro.mobile.dev | bash` is the official-style installer pattern documented for user review only; it must not be executed by the adapter. A safer descriptive alternative is to obtain the pinned release asset and compare it with the published `checksums_sha256.txt` before any user-approved local installation.

**Descriptive verification commands:** `maestro --version`; `maestro test --dry`; `maestro test --format junit <flow.yaml>`; `maestro mcp --help`. These commands require a user-installed, approved runtime and are not run in this phase.

**Security and maintenance:** Device runs can expose screenshots, UI text, logs, and test data. Require explicit target, consent, and privacy settings. Checksums are integrity evidence, not independent provenance attestation. Maturity is mature and active; confidence is high for capability classification and medium for release-environment behavior.

### Rank 4 — Google ARTEMIS

**Canonical URL:** `https://github.com/google/artemis` [4]. **Pinned provenance:** no release or tag observed; immutable head `351ca8422f7b5b54e80a9c1ce03a222e02415b6b`, dated 2026-09-29, unsigned.

**License and redistribution:** Apache-2.0. Preserve license, modification notices, applicable attribution, and NOTICE handling. Third-party material requires separate review. No source or dependency vendoring is proposed.

**Extracted capabilities:** Python automation core; Typer CLI commands `artemis` and `artemis-admin`; `python -m mcp_server`; FastAPI/Uvicorn admin console; Angular showcase UI; `artemis-client`; MCP tools `mobile_run_task`, `mobile_manage_task`, `mobile_get_device_state`, `mobile_inspect_trace`, and `mobile_diagnose`; ADB-driven device/emulator interaction; optional scrcpy and FFmpeg; trace and diagnostic output.

**Runtime and host compatibility:** Python 3.12+ and `uv`; Android device or emulator through ADB; optional scrcpy and FFmpeg; model/OCR credentials through environment variables. The admin console has no user accounts. Host/Origin protections exist, but external exposure must be loopback or a secure tunnel.

**Overlap risk:** Medium with post-build device automation and diagnostics. It has no evidence of Android project generation, Kotlin/Java generation, Gradle templates, or hosted cloud execution.

**Proposed adapter:** `external-verifier` for a user-supplied local installation or approved endpoint. Map task, diagnostic, trace, and artifact states into stable App Builder metadata. Require explicit app/device selection and confirmation for state-changing actions. Reject public unauthenticated endpoints. Do not clone, install, execute, vendor, or modify App Builder content implicitly.

**Descriptive installation command:** `uv sync --frozen` from a user-controlled checkout at the pinned SHA, followed by a separately reviewed local configuration step. This is descriptive only and not an installation recommendation in this phase.

**Descriptive verification commands:** `git rev-parse HEAD`; `python -m mcp_server --help`; `artemis --help`; `adb devices`; `curl --fail http://127.0.0.1:<approved-port>/health`. These require explicit local approval and are not run by the adapter.

**Security and maintenance:** ARTEMIS can install or manage an Accessibility Helper, collect screenshots/UI hierarchies/logs/traces, control devices, and invoke model providers. Redact secrets and traces. Keep endpoints loopback-only or tunneled securely. No release/tag and unsigned provenance reduce confidence. Maturity is alpha; confidence is medium-low for operational behavior.

### Rank 5 — GitHub Replica

**Canonical URL:** `https://github.com/github/replica` [5]. **Pinned provenance:** stable `hub-v2.0.0` at `4ad02d08c816e849adcab04ab3957c9c36fb9af0`; observed main head `5b13e88f1a620ad033befc28eedf104a35334544`.

**License and redistribution:** MIT. Bundled Mona Sans, Mona Sans Mono, and Hubot Sans fonts use SIL Open Font License 1.1 per NOTICE. Preserve MIT/OFL notices and comply with reserved font-name conditions. No asset copying is proposed.

**Extracted capabilities:** Local React starters using Minimal React/TanStack Router and CoreAI Sandbox/React Router; Copilot canvas preview; agent guidance and commands; a composite GitHub Action for static web prototype output and screenshots; optional TypeScript/Express/React Hub with PostgreSQL, authentication, artifact storage, and GitHub App dependencies. The Hub manifest includes an MCP SDK dependency, but no standalone Replica MCP server contract was verified.

**Runtime and host compatibility:** Local prototyping uses GitHub Copilot app, Git, Node.js/npm, Bash, curl, tar, and desktop facilities. Documented canvas hosts are macOS, Linux, and Windows. The Hub is optional operator-managed infrastructure. The GitHub Action uses pinned Node/Chromium environments and produces web artifacts, not Android builds.

**Overlap risk:** Medium-high with ideation, design-system work, browser preview, and collaborative review. It must remain a web prototyping reference. It does not provide Kotlin/Compose generation, Gradle builds, APK/AAB output, or Android device deployment.

**Proposed adapter:** `design-system-prototyping-reference`. Record capabilities and explicit non-capabilities. Set `integration_mode=metadata-only`, `execution_policy=never-execute-or-install-by-default`, and `mcp_server=unverified`. Treat URLs and examples as external references. Do not run starters, Copilot extensions, npm scripts, Actions, or Hub services.

**Descriptive installation command:** `git clone --no-checkout https://github.com/github/replica.git && cd replica && git fetch --depth=1 origin 4ad02d08c816e849adcab04ab3957c9c36fb9af0 && git checkout --detach 4ad02d08c816e849adcab04ab3957c9c36fb9af0`.

**Descriptive verification commands:** `git rev-parse HEAD`; `node --version`; `npm --version`; `find . -maxdepth 3 -type f \( -name 'package.json' -o -name 'README*' -o -name 'NOTICE*' \) -print | sort`; `git diff --exit-code 4ad02d08c816e849adcab04ab3957c9c36fb9af0`. These are documentation only.

**Security and maintenance:** The Hub is active-development reference infrastructure with PostgreSQL, identity, GitHub App, and artifact-storage dependencies. Mutable main, archive, or latest references must not replace the immutable pin. No separate Hub SBOM or attestation step was observed. Maturity is early-stage active development; confidence is medium.

**Constraint preservation:** GitHub Replica is retained strictly as a design-system-guided web prototyping tool. It must never be advertised or routed as a native Android code generator.

### Rank 6 — Craft Anything

**Canonical URL:** `https://github.com/storytold/craft-anything` [6]. **Pinned provenance:** stable `v0.7.0` at `147ae6fec8af767c5e90dc190794c2610431d52e`; observed main head `46ed8278a5bfaaf09c818c95bcdfd01e856014b2`.

**License and redistribution:** MIT OR Apache-2.0 with NOTICE and ATTRIBUTION obligations. Brand names, logos, and app icon are outside the open-source grant. Do not redistribute source, binaries, fonts, icons, or brand assets through this registry.

**Extracted capabilities:** Native desktop, CLI, WebAssembly/web, and MCP-related Rust crates; executable surfaces including `commands`, `mcp`, `setup`, `doctor`, and `rebuild`; agent-assisted external prototyping and inspection. It has no first-class skills directory and no Android App Builder package. Android support is inspection/format scope, not a native Android generation contract.

**Runtime and host compatibility:** Windows, macOS, Linux, FreeBSD, and WebAssembly/browser evidence. Source installation requires Rust 1.97 or newer and native Linux libraries for the desktop app. The system runs user-installed coding agents and user-owned provider credentials. No hosted Craft Anything service was established from the assessment.

**Overlap risk:** High with orchestration, CLI/MCP routing, and agent-assisted execution. Delegating native Android generation would bypass App Builder’s Gradle, testing, signing, provenance, and policy controls.

**Proposed adapter:** `external-prototyping-companion`. Record repository URL, stable tag/commit, observed head, license, early-alpha maturity, surfaces, and `native_android_generator=false`. Provide links and copyable descriptive verification commands only. Require explicit opt-in for future external verification. Prohibit auto-install, auto-run, vendoring, brand copying, automatic MCP registration, and native Android delegation.

**Descriptive installation command:** `git clone --no-checkout https://github.com/storytold/craft-anything.git && cd craft-anything && git fetch --depth=1 origin 147ae6fec8af767c5e90dc190794c2610431d52e && git checkout --detach 147ae6fec8af767c5e90dc190794c2610431d52e`.

**Descriptive verification commands:** `git rev-parse HEAD`; `rustc --version`; `cargo metadata --no-deps --format-version 1`; `git diff --exit-code 147ae6fec8af767c5e90dc190794c2610431d52e`. These are not executed in this phase.

**Security and maintenance:** Security policy covers hostile files, program execution, agent path escape, secret leakage, and plugin escape. Clean-room mode is not an OS sandbox. The moving main branch and nightly prerelease must remain separate from the stable pin. Maturity is early alpha; confidence is medium-low for compatibility.

**Constraint preservation:** Craft Anything remains explicitly early-stage. It is an external prototyping and inspection companion, not a native Android generator or a replacement for App Builder’s controlled build pipeline.

## License-risk register

| ID | Source | License obligation | Risk | Control |
|---|---|---|---|---|
| L1 | `03-android-skills` | Apache-2.0; preserve root and file-level notices | Medium | Keep content external; require per-file provenance review before excerpt redistribution |
| L2 | `04-agent-skills-android` | MIT notice preservation | Low-medium | Store attribution metadata; do not copy hooks or unreviewed files |
| L3 | `06-maestro` | Apache notices, modification marking, third-party/native dependency terms, trademarks | High | No vendoring or binary redistribution; retain external links and release provenance |
| L4 | `05-google-artemis` | Apache-2.0, NOTICE and third-party material review | Medium-high | Metadata-only adapter; no source/dependency redistribution |
| L5 | `02-github-replica` | MIT plus OFL 1.1 font notices and reserved-name conditions | Medium-high | Do not copy fonts/assets; display both license families if any future excerpt is approved |
| L6 | `01-craft-anything` | MIT OR Apache-2.0; NOTICE/ATTRIBUTION; trademarks and brand assets excluded | High | No vendoring, brand copying, binaries, icons, fonts, or logos |
| L7 | All | License status can change with future commits or embedded files | Medium | Pin full SHA, record retrieval time and hashes, review every pin or allowlist change |

## Dependency graph

```mermaid
graph TD
  A[Android App Builder authoritative core] --> G[Registry metadata layer]
  G --> S1[03 android/skills\nreference-only Markdown]
  G --> S2[04 agent-skills-android\nadvisory Markdown]
  G --> V1[06 Maestro\nexternal post-build verifier]
  G --> V2[05 Google ARTEMIS\nexternal device diagnostics]
  G --> P1[02 GitHub Replica\nweb design-system prototyping]
  G --> P2[01 Craft Anything\nearly-alpha external prototyping]
  S1 -. overlaps .-> S2
  S1 -. overlaps Android guidance .-> A
  S2 -. overlaps workflow guidance .-> A
  V1 -. overlaps device/E2E control .-> V2
  V1 -. result metadata only .-> A
  V2 -. result metadata only .-> A
  P1 -. design references only .-> A
  P2 -. inspection/prototyping only .-> A
  X[Blocked by default:\ninstall, execute, vendor, MCP auto-register] -.-> G
```

The graph has one authoritative node. External nodes may provide pinned context or user-approved result metadata. They do not become generators, policy authorities, package managers, or implicit runtimes.

## Acceptance-test matrix

| Test ID | Adapter | Acceptance condition | Failure action |
|---|---|---|---|
| T01 | All | Registry entry contains canonical URL, full SHA, tag/version status, license, maturity, confidence, and retrieval metadata | Reject entry |
| T02 | All | Refresh at a different SHA is detected and held for manual review | Block update |
| T03 | All | No clone, package install, archive extraction, subprocess, workflow, binary, or external download runs during metadata refresh | Fail closed and record event |
| T04 | All | No Android App Builder file, Gradle file, manifest, skill, or configuration is mutated | Abort transaction and restore state |
| T05 | All | License display preserves source-specific obligations and flags file-level uncertainty | Block redistribution |
| T06 | `03-android-skills` | Only allowlisted plugin JSON, `SKILL.md`, and `references/**/*.md` are read | Reject other paths |
| T07 | `03-android-skills` | Local App Builder instructions win over conflicting upstream skill text | Apply local precedence |
| T08 | `04-agent-skills-android` | Only allowlisted Markdown skills are injected on intent match | Suppress unmatched content |
| T09 | `04-agent-skills-android` | Bash hooks, validator, CI, npm package instructions, and host-install commands never execute | Block and log |
| T10 | `06-maestro` | Entry states Java 17+, supported hosts/targets, CLI and bundled MCP entry points | Mark incomplete |
| T11 | `06-maestro` | Adapter never writes MCP configuration, starts `maestro mcp`, uploads Cloud data, or runs a device flow without explicit approval | Require confirmation |
| T12 | `06-maestro` | Imported result includes application ID, target, tool version, flow identifier, and privacy status | Reject unverifiable result |
| T13 | `05-google-artemis` | Entry states no release/tag, full SHA, Python 3.12+, ADB, and endpoint constraints | Mark low-confidence pin |
| T14 | `05-google-artemis` | Public unauthenticated endpoint is rejected; state-changing device actions require device/app confirmation | Block request |
| T15 | `05-google-artemis` | Screenshots, traces, logs, credentials, and model-provider secrets are redacted or excluded | Reject result |
| T16 | `02-github-replica` | Capability label says design-system-guided web prototyping | Fail metadata validation if native Android is claimed |
| T17 | `02-github-replica` | Entry explicitly excludes Kotlin/Compose, Gradle, APK/AAB, and device deployment | Reject capability expansion |
| T18 | `02-github-replica` | MCP SDK dependency is not represented as a verified standalone MCP server | Remove MCP capability |
| T19 | `01-craft-anything` | Maturity is labeled early alpha and stable tag is distinct from moving main/nightly | Reject misleading maturity or provenance |
| T20 | `01-craft-anything` | `native_android_generator=false`; Gradle, signing, tests, manifests, and Play checks remain local | Block delegation |
| T21 | All | Adapter output is metadata or externally supplied result metadata only | Reject generated source/artifact output |
| T22 | All | Pin update requires manual review of license, capabilities, overlap, security, and acceptance tests | Hold update |

## Maintenance policy

Keep each entry as a small registry record rather than a copied implementation. Record the canonical URL, stable tag when available, full commit, observed head, retrieval time, license facts, hashes for allowlisted content, and review status. Re-review when a tag moves, a new release appears, a license or NOTICE changes, an MCP claim changes, a runtime prerequisite changes, or an upstream workflow gains write or device permissions.

Do not let external skills outrank local security, architecture, testing, provenance, signing, or Play policy instructions. Do not infer a native Android generator from a web prototype, an agent skill collection, an automation framework, or an MCP SDK dependency.

## References

[1]: https://github.com/android/skills "Android skills repository"
[2]: https://github.com/GuillemRoca/agent-skills-android "Agent Skills Android repository"
[3]: https://github.com/mobile-dev-inc/Maestro "Maestro repository"
[4]: https://github.com/google/artemis "Google ARTEMIS repository"
[5]: https://github.com/github/replica "GitHub Replica repository"
[6]: https://github.com/storytold/craft-anything "Craft Anything repository"


## 0.5.0 focused expansion — GitHub Replica design/prototype bridge

This focused expansion keeps GitHub Replica as a **design-system-guided interactive web prototyping tool**. It does not claim Kotlin/Compose generation, Android project generation, APK/AAB output, or device deployment.

### Current reviewed upstream boundary

- Stable reference retained: `hub-v2.0.0` at `4ad02d08c816e849adcab04ab3957c9c36fb9af0`.
- Current documentation/source review head: `5b13e88f1a620ad033befc28eedf104a35334544`.
- Product parts inspected: Starter, Copilot canvas extension, optional Replica Hub, GitHub build action, and Replica learning preview.
- Local requirements: GitHub Copilot app/sign-in, Git, Node.js/npm matching the starter engine, Bash, curl, tar, and `lsof` on macOS/Linux. Windows uses documented native limitations and Git Bash/PowerShell fallbacks.
- Hub requirements: operator-managed PostgreSQL, authentication, artifact storage, connected GitHub App, and container deployment by immutable digest. Hub is not required for a local prototype trial.
- Root package engine observed at review head: Node `^24.15.0 || ^26.0.0`.
- License: MIT Replica code; Mona Sans, Mona Sans Mono, and Hubot Sans fonts are OFL 1.1 under `NOTICE.md`. No upstream source, font, starter, binary, Docker image, or action is vendored.

### Isolated adapter

The additive bridge consists of:

- `references/integration-assessment/replica-bridge/replica-to-compose-contract.json` — versioned translation contract.
- `scripts/replica_bridge/extract_design_contract.py` — dependency-free JSON metadata extractor; no network, subprocess, installer, or Kotlin generation.
- `references/integration-assessment/replica-bridge/fixtures/replica-prototype-contract.json` — synthetic prototype contract fixture.
- `tests/test_replica_bridge.py` — offline tests for extraction, mapping, disablement, and regression gates.
- `references/integration-assessment/replica-bridge/README.md` and review addendum — host fallbacks, provenance, licensing, and operator boundaries.

The extractor covers design tokens, color roles, typography, spacing, sizing, component definitions and variants, navigation structures, interaction states, responsive behavior, accessibility annotations, and screenshot references. Known values map to existing Material 3/Threadline Compose roles and components. Unknown values are marked `review-required`; the adapter never invents Kotlin, hard-coded feature tokens, or new UI assets.

### Translation and lifecycle contract

Existing Compose tokens, components, Navigation 3 contracts, accessibility helpers, and screenshot baselines remain authoritative. The bridge proposes named wrappers such as `ReplicaButtonAdapter` and `ReplicaCardAdapter` as migration-safe contracts only; it does not replace or edit current components. Replica breakpoints are advisory and require WindowSizeClass/adaptive-layout review. Screenshots remain references and are not copied automatically.

The bridge is independently installable as a metadata/script directory, updateable through a separately reviewed pin and contract version, and disableable with `--disabled` or by omitting the bridge directory. Disabled mode produces no extracted contract and no Compose changes. The native Copilot/Canvas/Hub path is intentionally unavailable by default; the fallback is a neutral JSON export, design-contract note, or user-supplied screenshot manifest.

### Focused acceptance tests

1. Prototype creation is represented by a neutral fixture without invoking Replica, Copilot, Hub, npm, Docker, or a browser.
2. Design-contract extraction emits all requested metadata categories and preserves the reviewed Replica commit.
3. Known color, typography, spacing, sizing, and component values map to existing Compose contracts.
4. Unknown tokens/components are `review-required` and block implementation promotion.
5. Navigation and responsive metadata remain advisory inputs to existing Navigation 3/WindowSizeClass contracts.
6. Accessibility annotations require labels/content descriptions, state semantics, 48dp touch targets, heading/decorative annotations, and review of gaps.
7. Screenshot references remain external/reference-only and reject production-data assumptions.
8. Disabled mode produces no extracted contract and reports no source or Compose mutation.
9. The bridge adds no Gradle dependency, Kotlin/Java file, resource, font, web asset, or existing-token replacement.
10. Existing Compose regression tests and design-system validation remain the source of truth for implementation behavior.
