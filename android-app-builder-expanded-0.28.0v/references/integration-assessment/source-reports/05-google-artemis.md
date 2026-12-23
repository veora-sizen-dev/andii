# google/artemis integration-source assessment

**Verdict:** ARTEMIS is a source-available Python Android automation and testing platform. It exposes a Typer CLI, a native MCP server, a FastAPI/Uvicorn administration console, a remote Python client, and a browser UI. It can be a useful optional verification adapter for Android App Builder outputs. It is not an Android project generator, native Android code generator, agent skill package, or hosted cloud service. Integration should remain metadata-only and opt-in.

## Scope and evidence basis

This assessment covers exactly one public GitHub repository: [google/artemis](https://github.com/google/artemis). Repository content was read as untrusted data through GitHub metadata, Git trees, raw files, and the GitHub API. No repository code, installer, clone, package, container, or executable was run.

The observed default-branch head is `351ca8422f7b5b54e80a9c1ce03a222e02415b6b`, dated 2026-09-29, with commit message `fix: server status, CLI entrypoint, replay and test issues`. GitHub reports that commit as unsigned. The same SHA is used as the recommended immutable integration pin because the repository has no published release tag. This is an auditable commit pin, not a vendor-declared stable release. [1] [2] [3]

## Identity, maturity, and release state

GitHub metadata describes ARTEMIS as turning natural-language instructions into Android automation, collecting logs, and integrating with AI coding assistants. The repository is public, non-fork, unarchived, and uses `main` as its default branch. At the time of observation, GitHub reported 18,238 stars, 2,037 forks, 193 open issues, and a protected `main` branch. These are community and repository-operations signals, not a warranty of production readiness. [1]

There are no GitHub Releases and no Git tags in the API responses. The root package declares version `1.0`, while the separate `artemis-client` package declares version `0.1.0` and the PyPI classifier `Development Status :: 3 - Alpha`. The absence of a release tag, the unsigned head commit, and the alpha client classifier make release stability uncertain. A consumer should pin the exact commit and record the tree hash rather than follow `main`. [4] [5] [6]

The repository contains a GitHub Actions CI workflow for Python 3.12 on Ubuntu and Windows, an Angular frontend build on Ubuntu, package build and smoke tests, Ruff formatting and linting, Pyright checks, deterministic tests, and a 60% coverage floor for the selected suites. Device, cloud, manual, and end-to-end tests are explicitly excluded from GitHub-hosted CI. This is a meaningful engineering signal, but it does not establish coverage of real-device behavior. [7]

## What the source tree contains

The immutable tree includes these functional areas:

| Area | Evidence in the tree | Classification | Relevance to Android App Builder |
|---|---|---|---|
| `artemis/` | Drivers, runtime, graph, LLM, memory, interfaces, MCP helpers, CLI, and main modules | Core Python source | Can exercise and diagnose an app after App Builder produces an APK or running app |
| `mcp_server/` | `server.py`, `base.py`, `tools/`, `rules.md`, background runners, notifiers, utilities | Native MCP server plus agent guidance | Optional agent-facing test and diagnostics bridge; not an Android code generator |
| `apps/admin_console/` | FastAPI/Uvicorn console and security middleware | Local web application | Human-operated run/replay/device console; not a cloud SaaS dependency |
| `apps/showcase_ui/` | Angular frontend and package lock | Browser UI source and build artifacts | Visualization and task-control UI only |
| `packages/artemis-client/` | Separate zero-runtime-dependency Python client package | SDK/client library | A clean metadata target for a remote verification adapter |
| `scripts/` | Dependency installers, start scripts, diagnostics, acceptance helpers, quality checks | Operational scripts | Descriptive verification references only; do not vendor or execute them |
| `tests/` and client tests | Unit, integration, device, E2E, and tooling test trees | Test source | Acceptance-test ideas and evidence of intended operating modes |
| `config/`, `third_party/`, `docs/` | Runtime configuration, vendored/third-party material, documentation/assets | Configuration, notices, docs | Requires separate provenance and redistribution review if ever redistributed |
| `Dockerfile`, `Makefile`, `start.sh`, `start.bat` | Build and operational entry points | Install/run wrappers | Demonstrates host prerequisites and local-server model |

This classification distinguishes source code from skills, MCP, CLI, templates, docs, and services. ARTEMIS includes `mcp_server/rules.md`, but that file is agent behavior guidance for mobile testing. It is not an installable Android App Builder skill package. The repository has no Android Studio project template, Gradle application generator, Kotlin/Java code-generation pipeline, or native Android UI scaffolding generator in the reviewed source-tree evidence. [8] [9] [10]

## Installation model and supported hosts

The root README documents a Python 3.12+ environment managed with `uv`, an Android device or emulator with USB debugging, and host-side tools including ADB, scrcpy, FFmpeg, and Python/uv. The documented quick start uses `./start.sh` on macOS/Linux and `start.bat` in Windows PowerShell. The README also documents direct CLI use through `uv run artemis run ...`. These are descriptive commands only and were not run. [8]

The root package depends on Python libraries for LangGraph/LangChain orchestration, MCP, Google/OpenAI/Anthropic model SDKs, Pydantic, ADB utilities, UIAutomator2, Typer, Rich, FastAPI/Uvicorn, HTTP, image/video processing, and telemetry. The workspace is managed through `pyproject.toml` and `uv.lock`; there is no root `requirements.txt` in the observed tree. The Angular UI has its own npm lockfile. [11] [12]

The Dockerfile builds the Angular UI with Node 22, builds Python wheels with Python 3.12, installs ADB in a Python 3.12 slim runtime, and starts `apps.admin_console.server:app` on port 8080. The Dockerfile explicitly warns that the console has no user authentication and recommends publishing the port only to loopback, with remote access through a Tailscale or SSH tunnel. This is a local or self-hosted service model, not an ARTEMIS-hosted cloud API. [13]

The README says the MCP server supports stdio and documents an SSE mode. The server implementation defaults to stdio and exposes an SSE host/port path in `mcp_server/server.py`. The documented MCP clients include Antigravity, Cursor, Claude Code, OpenClaw, Windsurf, Codex, VS Code, Cline/Roo, and related IDE environments. The MCP tool catalog includes `mobile_run_task`, `mobile_manage_task`, `mobile_get_device_state`, `mobile_inspect_trace`, and `mobile_diagnose`. [14] [15]

The standalone `artemis-client` package has no runtime dependencies, requires Python 3.10 or newer, and is intended to call a remote ARTEMIS host over HTTP. This package is the least invasive possible future execution boundary, but it still requires a separately running ARTEMIS service and a connected Android device on that host. [16]

## Executable entry points

The root `pyproject.toml` declares two console scripts:

- `artemis = artemis.interfaces.cli.main:cli`
- `artemis-admin = apps.admin_console.server:main`

The CLI registers commands for `ui`, `restart`, `stop`, `status`, `run`, `init`, `doctor`, `batch`, `mcp`, `server`, `trace`, and `helper`. The `run` command executes an autonomous task on a mobile device. The `doctor` command checks prerequisites and device state. The `mcp` command starts or configures the MCP server. The `helper` command manages the Accessibility Helper APK on an attached device. [11] [17]

The module entry point `python -m mcp_server` starts the MCP server. The Docker entry point starts the admin console with Uvicorn. The Makefile provides descriptive targets for setup, installation, UI start/stop/status, diagnostics, deterministic tests, integration tests, device tests, linting, type checking, and package-quality checks. [13] [18]

These entry points have real device and host effects. A metadata-only Android App Builder adapter must not invoke them implicitly, must not install the Accessibility Helper APK, and must require an explicit user-selected verification action with a visible device, host, model, and credential boundary.

## Configuration, credentials, and security posture

The environment template accepts keys for Gemini/Google, OpenAI, Anthropic, OpenRouter, and xAI providers, plus optional OCR credentials. It also configures ADB host/port, device-awake behavior, UI hierarchy backend, Accessibility Helper auto-install behavior, and the default execution profile. This means an adapter would need to treat environment names and test prompts as sensitive metadata and must never copy secrets into generated project files, logs, MCP arguments, or chat messages. [19]

The admin-console security module states that ARTEMIS runs without user accounts: whoever can reach the TCP port is the operator. It implements Host validation against DNS rebinding, Origin validation against cross-site requests, baseline security headers, and `no-store` behavior for API paths. It permits non-browser SDK, curl, CLI, and MCP clients without an Origin header. It also supports an environment switch that disables the Origin guard. [20]

The Dockerfile's no-auth warning is the controlling deployment risk. A future integration should default to a loopback-only endpoint, require explicit opt-in for a remote URL, reject unsecured public endpoints, and display that ARTEMIS has operator-level access to the selected Android device. The `mcp_server` implementation writes launch and stderr diagnostics under `scratch/`; the adapter should assume traces, screenshots, UI hierarchies, logs, webhook payloads, and model prompts may contain user data.

The repository has no `SECURITY.md` at the observed default-branch path. GitHub metadata reports enabled issues, pull requests, and a protected default branch, but these signals do not replace a published vulnerability policy. [1]

The CI workflow runs `scripts/check_dependency_sources.py` before installation. That script checks that Python artifacts come from the public PyPI registry and Python wheel files from `files.pythonhosted.org`, while npm packages must resolve from `registry.npmjs.org`. This is a useful provenance check for the repository's own CI. It does not make arbitrary future installations safe and does not cover all transitive behavior. [7] [21]

## License and redistribution terms

GitHub identifies the repository license as Apache License 2.0, SPDX identifier `Apache-2.0`. The root `LICENSE` grants broad copyright and patent permissions subject to the license conditions. Redistribution requires providing the license, marking modified files, retaining applicable copyright/patent/trademark/attribution notices, and carrying forward a readable `NOTICE` file if the distributed work includes one. The license does not grant trademark rights and provides the software without warranty. [1] [22]

The tree also contains `third_party/` and package metadata for `third_party.mobile_use`, including `LICENSE`, `NOTICE`, and `METADATA` files. A metadata-only adapter should link to the upstream repository and immutable commit rather than redistribute source or third-party code. If a later implementation vendors any ARTEMIS component, it must produce a license and notice inventory for the root project and every included third-party component. [10] [12]

## Android App Builder overlap and duplication risk

The overlap is complementary rather than duplicative. ARTEMIS consumes a device, emulator, APK, or running app and performs natural-language interaction, screenshots, UI hierarchy inspection, log/trace collection, diagnosis, and replay. Android App Builder produces or edits the Android application. ARTEMIS therefore belongs in a post-build validation or exploratory QA category.

The main duplication risk is accidental reimplementation of a device runner, MCP tool surface, or autonomous UI agent inside Android App Builder. The adapter should reference ARTEMIS capabilities as external metadata and should not copy its `mcp_server`, `rules.md`, CLI wrappers, Python dependencies, Angular console, or model orchestration. It should also avoid presenting ARTEMIS as a template, starter app, native Android SDK, or code generator.

Craft Anything should remain classified as early-stage until direct evidence supports a stronger maturity label. GitHub Replica should remain classified as a design-system-guided prototyping tool, not a native Android code generator. Neither classification changes the ARTEMIS finding: ARTEMIS is a runtime Android automation/test system, not a project-generation peer.

## Proposed metadata-only integration adapter

Add one registry record to Android App Builder's integration metadata, without modifying or vendoring the Android App Builder package and without adding an automatic installer. Suggested shape:

```json
{
  "id": "google-artemis",
  "kind": "android-runtime-verification",
  "repo": "https://github.com/google/artemis",
  "license": "Apache-2.0",
  "pin": "351ca8422f7b5b54e80a9c1ce03a222e02415b6b",
  "release": null,
  "maturity": "active-source-no-release-alpha-client",
  "requires": {
    "host": ["Python >= 3.12", "uv", "ADB", "optional scrcpy", "optional FFmpeg"],
    "device": ["Android device or emulator", "USB debugging"],
    "secrets": ["user-supplied model/OCR credentials when needed"]
  },
  "entrypoints": {
    "cli": "artemis run",
    "mcp": "python -m mcp_server",
    "client": "artemis-client >= 0.1.0"
  },
  "capabilities": ["natural-language Android task execution", "device state", "screenshots", "UI hierarchy", "traces", "diagnostics", "MCP"],
  "does_not_provide": ["Android project generation", "Kotlin/Java generation", "Gradle templates", "hosted cloud execution"],
  "default_policy": "metadata-only; explicit user-triggered verification; loopback or authenticated tunnel only"
}
```

The adapter should expose a post-build action such as “Verify built app with ARTEMIS” only when the user has configured an ARTEMIS endpoint or explicitly selected a local installation. It should pass a generated test intent and app identifier as data, then display the returned success/failure state, trace identifier, selected device serial, and artifact links. It should not pass credentials through prompts or persist screenshots and logs by default.

The adapter should pin by full commit SHA, show a warning that no GitHub release/tag was observed, link the Apache-2.0 license, and record that the exact commit is unsigned. It should maintain an allowlist for endpoint schemes and hosts, reject public unauthenticated HTTP URLs, and require a confirmation step before any command that can install an APK, install the Accessibility Helper, change device state, or execute a non-read-only task.

## Descriptive installation and verification commands

The following commands describe upstream-documented procedures. They were not executed during this assessment.

```bash
# Pin source inspection to the immutable commit.
git fetch https://github.com/google/artemis.git 351ca8422f7b5b54e80a9c1ce03a222e02415b6b
git checkout --detach 351ca8422f7b5b54e80a9c1ce03a222e02415b6b

# Install the locked development environment after reviewing the source and lockfiles.
uv sync --dev --locked

# Run the repository's documented deterministic quality checks.
uv run ruff format --check .
uv run ruff check .
uv run pyright --project pyright-core.json
uv run pytest

# Verify package and CLI surfaces in a clean environment.
uv build --package artemis-client --wheel --out-dir dist
uv build --package artemis --wheel --sdist --out-dir dist
artemis --version
artemis --help

# Start the local MCP server over stdio.
python -m mcp_server

# Run a user-approved task against an explicitly selected device.
uv run artemis run "Open the target app and verify the expected screen" --profile flash
```

A verifier should additionally record Python, uv, ADB, device serial, endpoint bind address, commit SHA, model provider, and whether the test used a real device or emulator. It should redact API keys and avoid uploading traces unless the user explicitly requests that behavior.

## Acceptance-test ideas

1. **Metadata integrity:** the registry record resolves to `google/artemis`, the full pin equals `351ca8422f7b5b54e80a9c1ce03a222e02415b6b`, the license is Apache-2.0, and release status is “none observed.”
2. **Classification:** the UI labels ARTEMIS as Android runtime verification/automation and never as an Android generator, template, agent skill package, or hosted service.
3. **No implicit execution:** merely enabling the metadata record performs no clone, install, package resolution, MCP launch, ADB connection, APK install, helper install, or model call.
4. **Explicit execution boundary:** a user-triggered verification action requires an endpoint or local installation, an app/package target, a selected device or emulator, and confirmation of device-changing operations.
5. **Endpoint safety:** reject public unauthenticated HTTP endpoints; permit loopback and explicitly configured secure tunnel endpoints; surface the upstream no-auth warning.
6. **Secret hygiene:** API keys, `.env` values, MCP environment blocks, and webhook URLs do not appear in generated project files, logs, test prompts, or telemetry.
7. **Result mapping:** map ARTEMIS success, failure, timeout, blocked, and diagnostic states to stable App Builder statuses while retaining trace IDs and redacted artifact links.
8. **Offline/project-only mode:** Android App Builder remains fully usable when ARTEMIS is absent, unconfigured, unreachable, or declined.
9. **License display:** show the Apache-2.0 link and upstream commit pin; do not redistribute repository or third-party source through the metadata adapter.
10. **Regression guard:** changing the upstream pin or adding a release must require a metadata review that rechecks entry points, dependency manifests, security posture, and the no-generator classification.

## Uncertainty labels

- **Observed:** GitHub API metadata, default-branch head SHA, recursive tree paths, README claims, manifests, Dockerfile, Makefile, MCP files, CLI module, security module, CI workflow, and license text.
- **Observed but not release-stable:** the exact commit is immutable and auditable, but no release/tag was observed and the head commit is unsigned.
- **Not verified:** actual device success rates, AndroidWorld benchmark reproduction, model-provider quality, end-to-end security under every deployment topology, and behavior of scripts or binaries, because no repository content was executed.
- **Adapter recommendation:** metadata-only, opt-in, explicit user action, full-SHA pin, no vendoring, and no modification of Android App Builder.

## References

[1]: https://api.github.com/repos/google/artemis "GitHub repository metadata for google/artemis"
[2]: https://api.github.com/repos/google/artemis/commits/main "GitHub API default-branch head commit"
[3]: https://api.github.com/repos/google/artemis/git/trees/main?recursive=1 "GitHub API recursive default-branch source tree"
[4]: https://api.github.com/repos/google/artemis/releases?per_page=20 "GitHub API releases for google/artemis"
[5]: https://api.github.com/repos/google/artemis/tags?per_page=100 "GitHub API tags for google/artemis"
[6]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/packages/artemis-client/pyproject.toml "artemis-client package metadata at the pinned commit"
[7]: https://raw.githubusercontent.com/google/artemis/main/.github/workflows/ci.yml "ARTEMIS GitHub Actions CI workflow"
[8]: https://raw.githubusercontent.com/google/artemis/main/README.md "ARTEMIS README"
[9]: https://api.github.com/repos/google/artemis/git/trees/351ca8422f7b5b54e80a9c1ce03a222e02415b6b?recursive=1 "ARTEMIS recursive tree at the immutable commit"
[10]: https://api.github.com/repos/google/artemis/contents/mcp_server?ref=351ca8422f7b5b54e80a9c1ce03a222e02415b6b "ARTEMIS MCP server directory metadata"
[11]: https://raw.githubusercontent.com/google/artemis/main/pyproject.toml "ARTEMIS Python project manifest"
[12]: https://raw.githubusercontent.com/google/artemis/main/setup.py "ARTEMIS setuptools packaging configuration"
[13]: https://raw.githubusercontent.com/google/artemis/main/Dockerfile "ARTEMIS Dockerfile"
[14]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/mcp_server/README.md "ARTEMIS MCP server README"
[15]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/mcp_server/server.py "ARTEMIS MCP server implementation"
[16]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/packages/artemis-client/pyproject.toml "ARTEMIS remote client manifest"
[17]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/artemis/interfaces/cli/main.py "ARTEMIS CLI entry point"
[18]: https://raw.githubusercontent.com/google/artemis/main/Makefile "ARTEMIS Makefile operational targets"
[19]: https://raw.githubusercontent.com/google/artemis/main/.env.example "ARTEMIS environment configuration template"
[20]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/apps/admin_console/core/security.py "ARTEMIS admin-console security middleware"
[21]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/scripts/check_dependency_sources.py "ARTEMIS dependency-source verification script"
[22]: https://raw.githubusercontent.com/google/artemis/351ca8422f7b5b54e80a9c1ce03a222e02415b6b/LICENSE "Apache License 2.0 text in ARTEMIS"
