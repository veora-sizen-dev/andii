# GitHub Replica integration-source report

## Decision

**Integration posture: metadata-only, opt-in reference adapter. Do not vendor or execute Replica.** GitHub Replica is an open-source, design-system-guided interactive prototyping system. It uses the GitHub Copilot app and a local web starter to turn guidance into interactive prototypes. It is not a native Android code generator, and the inspected repository does not provide an Android Gradle project, Kotlin/Java generator, Compose generator, Android SDK integration, APK/AAB build pipeline, or Android device deployment path.

For Android App Builder, Replica is adjacent to the design/prototyping phase. It may be useful as an external reference link, a prototype-preview handoff, or a design-system-guidance source. It must not be presented as an Android implementation backend. This report proposes a metadata-only adapter that records the external repository and its capabilities without installing, cloning, copying, or running repository code.

**Evidence date:** 2026-12-12. Repository contents were treated as untrusted data. No repository command, installer, clone, package installation, Docker image, GitHub Action, or source entry point was executed.

## Repository identity and pinned evidence

| Field | Observed evidence |
|---|---|
| Repository | [`github/replica`](https://github.com/github/replica) |
| Description | GitHub API describes it as “Interactive prototyping tools for your team.” [`GET /repos/github/replica`](https://api.github.com/repos/github/replica) |
| Visibility and ownership | Public, non-fork repository owned by the `github` organization. [`GET /repos/github/replica`](https://api.github.com/repos/github/replica) |
| Default branch | `main`. [`GET /repos/github/replica`](https://api.github.com/repos/github/replica) |
| Default-branch head | `5b13e88f1a620ad033befc28eedf104a35334544`; the GitHub API reports a verified signature and commit time `2026-12-12T01:02:11Z`. [`GET /commits/main`](https://api.github.com/repos/github/replica/commits/main) |
| Stable pinned release | `hub-v2.0.0`, tag ref object resolves to commit `4ad02d08c816e849adcab04ab3957c9c36fb9af0`. [`GET /git/ref/tags/hub-v2.0.0`](https://api.github.com/repos/github/replica/git/ref/tags/hub-v2.0.0) |
| Latest release observed | `hub-v2.0.0`, published 2026-12-10. The official releases API lists it first and marks it non-prerelease. [`GET /releases`](https://api.github.com/repos/github/replica/releases?per_page=20) |
| Release image | `ghcr.io/github/replica-hub:2.0.0`, for `linux/amd64` and `linux/arm64`; release notes instruct operators to resolve and deploy by digest. [`hub-v2.0.0` release notes](https://github.com/github/replica/releases/tag/hub-v2.0.0) |
| Repository activity | Created 2026-10-15; API reports updated 2026-12-11 and pushed 2026-12-12, with 566 stars, 74 forks, 38 open issues, and 5 subscribers at capture time. These are maturity signals, not quality guarantees. [`GET /repos/github/replica`](https://api.github.com/repos/github/replica) |
| Release history | `hub-v1.0.0`, `hub-v1.0.1`, and `hub-v2.0.0` are visible release tags. `rails-final` preserves the retired Rails Hub. [`tags`](https://github.com/github/replica/tags), [`releases`](https://github.com/github/replica/releases) |

### Uncertainty labels

- **Observed:** directly stated by an official GitHub API response, raw file, or official GitHub documentation page linked below.
- **Inferred:** a bounded conclusion from observed repository structure, manifests, or documentation.
- **Unknown:** not established by the inspected authoritative material. Unknown does not authorize assuming support.

## What the repository contains

The README defines five parts: **Starter**, **Copilot canvas extension**, **Replica Hub**, **GitHub build action**, and **Replica learning (preview)**. [`README.md`](https://raw.githubusercontent.com/github/replica/main/README.md)

| Surface | Classification | Observed role | Android App Builder relevance |
|---|---|---|---|
| `starters/` and `scripts/install-starter.sh` | Templates plus installer | Creates an independent local web-prototype repository from a selected starter. The catalog lists `minimal` (React/TanStack Router) and `coreai` (React Router/CoreAI components). [`catalog.tsv`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/starters/catalog.tsv), [`install-starter.sh`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/scripts/install-starter.sh) | Design/prototype handoff only; not Android project scaffolding. |
| `.github/extensions/replica-prototype/` | GitHub Copilot canvas extension source | Contains extension metadata, JavaScript/TypeScript modules, tests, assets, server discovery, preview connection, comment/review actions, and agent commands. [`tree at main head`](https://api.github.com/repos/github/replica/git/trees/5b13e88f1a620ad033befc28eedf104a35334544?recursive=1), [`extension README`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/.github/extensions/replica-prototype/README.md) | Could be linked as a browser preview workflow; no Android build output. |
| `starters/shared/.agents/` and related guidance | Agent skills/context/templates | Starter setup includes shared skills and context templates; the installer explicitly checks for these paths before extracting a starter. [`install-starter.sh`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/scripts/install-starter.sh) | Possible design-guidance metadata source, but do not import instructions or execute them. |
| `actions/build/action.yml` | Composite GitHub Action | Builds static prototype output in a pinned Node container, optionally captures Chromium screenshots, packages output, and uploads an artifact. [`action.yml`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/actions/build/action.yml) | CI artifact/reference only; not an Android action. |
| `hub/` | Optional cloud/self-hostable service | TypeScript, Express, React, Vite, Prisma/PostgreSQL, workers, sign-in, GitHub App integration, previews, saved reviews, and artifact storage. [`hub/README.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/README.md), [`deployment.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/docs/deployment.md) | Cloud/service dependency is outside a local Android builder; adapter must not imply it is required. |
| MCP | MCP server | **Unknown/not observed as a standalone server entry point.** `hub/package.json` declares `@modelcontextprotocol/sdk`, but the inspected official tree and README do not establish a separately installable or documented Replica MCP server. [`hub/package.json`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/package.json) | Do not advertise an MCP integration without a later source-level verification of a specific server entry point and protocol contract. |
| CLI | CLI/tooling | The repository has shell scripts and Node script entry points, but no evidence of a published general-purpose `replica` npm CLI. The starter installer is downloaded as a shell script and is not a native Android CLI. [`local-prototyping.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/docs/local-prototyping.md), [`package.json`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/package.json) |

## Installation model and supported hosts

Local prototyping is documented as requiring the GitHub Copilot app, Git, Node.js/npm, Bash, `curl`, `tar`, and `lsof` on macOS/Linux. Native Windows uses Git Bash, built-in `netstat`, and PowerShell. The local path does not require Hub, Docker, a domain, a GitHub repository, or GitHub CLI for initial creation. [`docs/local-prototyping.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/docs/local-prototyping.md)

The canvas documentation states that preview discovery and startup support macOS, Linux, and Windows, with Windows startup and policy limitations. Automatic startup recognizes common web scripts such as Vite, Next.js, Astro, React Router, webpack dev-server, Vue CLI, and Create React App. The extension’s containment is process-lifetime management, not a sandbox, and only trusted scripts should be started. [`extension README`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/.github/extensions/replica-prototype/README.md)

The Hub is a separate operator-managed deployment. Its documented runtime combines frontend, API, and workers in one image and requires PostgreSQL, authentication configuration, artifact storage, and a connected GitHub App for the hosted feature set. The Azure path is described as a named non-production reference installation, not a managed Replica service or production-readiness guarantee. [`hub/README.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/README.md), [`hub/docs/deployment.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/docs/deployment.md)

**Android overlap finding — Observed/Inferred:** the supported local hosts are desktop operating systems and the product output is a web prototype. No Android host support, Android SDK, Kotlin, Java, Gradle, Compose, XML layout, APK/AAB, emulator, or device-deployment artifact was identified in the inspected root listing, tree evidence, README, starter catalog, and package manifests. Replica therefore should be classified as a **design-system-guided prototyping tool**, not a native Android code generator.

## Dependency manifests and executable entry points

The root `package.json` is private and only provides formatting and infrastructure setup scripts. It declares Node `^24.15.0 || ^26.0.0`. [`root package.json`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/package.json)

The Hub manifest is also private, uses Node `^24.15.0 || ^26.0.0`, and exposes executable scripts for API development, frontend development, workers, database migrations, setup, extension builds/tests, browser tests, and production start. It includes React, React Router, Vite, Express, Prisma, PostgreSQL, WebSocket, Azure storage/identity, OpenTelemetry, the Copilot SDK, and the MCP SDK. [`hub/package.json`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/package.json)

Important entry-point classes are:

- **Starter installer:** `scripts/install-starter.sh`, downloaded from the public `main` archive by the documented quick start.
- **Hub development:** `npm run dev`, `npm run dev:api`, `npm run dev:live`.
- **Hub production:** `npm run build` followed by `npm start` / `node dist/server/index.js`.
- **Workers:** `worker:on-demand`, `worker:scheduled`, and compiled `start:worker:*` scripts.
- **Canvas extension:** extension module files under `.github/extensions/replica-prototype/`, built/tested through Hub scripts.
- **GitHub Action:** `actions/build/action.yml`, a composite action rather than a standalone executable package.

The build action uses Node 24 and a digest-pinned `node:24-bookworm` container for the prototype build. It runs `npm ci`, `npm run build`, and optional Playwright Chromium screenshot capture inside the GitHub Actions job. [`actions/build/action.yml`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/actions/build/action.yml)

## Security posture and maturity signals

**Observed positive signals:**

- GitHub API reports a verified signature for the `main` head commit and for the `hub-v2.0.0` release commit. [`main commit`](https://api.github.com/repos/github/replica/commits/main), [`v2 commit`](https://api.github.com/repos/github/replica/commits/4ad02d08c816e849adcab04ab3957c9c36fb9af0)
- The repository has active CI workflows for repository, scripts, starters, Hub, Windows canvas diagnostics, CodeQL, AI security scanning, dependency graph, Dependabot updates, and dependency reachability. [`workflow list`](https://api.github.com/repos/github/replica/actions/workflows)
- Repository metadata reports Dependabot configuration and dependency-review action enablement. [`repository metadata`](https://api.github.com/repos/github/replica)
- The README documents local privacy boundaries and advises keeping credentials and real customer data out of prototypes. Learning data is stored locally under `.replica/learning/` only after approval. [`README.md`](https://raw.githubusercontent.com/github/replica/main/README.md)
- The canvas documentation describes capability tokens, loopback checks, URL validation, explicit error handling, process ownership, and no silent retry for uncertain writes. [`extension README`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/.github/extensions/replica-prototype/README.md)
- `SECURITY.md` requests coordinated disclosure by email to `opensource-security@github.com`, not public issues or discussions. The GitHub security page reports no published security advisories at capture time. [`SECURITY.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/SECURITY.md), [`security page`](https://github.com/github/replica/security)

**Maturity limits:**

- **Observed:** the repository was created only about two months before this review, and the TypeScript Hub release is the first release of a replacement application. The release notes explicitly say it is a new application rather than an in-place upgrade from Rails Hub. [`hub-v2.0.0 release`](https://github.com/github/replica/releases/tag/hub-v2.0.0)
- **Observed:** Hub documentation says it is under active development and does not provide a production-readiness guarantee. The Azure path is non-production reference infrastructure. [`README.md`](https://raw.githubusercontent.com/github/replica/main/README.md), [`hub/README.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/README.md)
- **Observed:** the release notes say there is no separate SBOM or attestation step in the Hub release workflow. [`hub-v2.0.0 tag notes`](https://github.com/github/replica/tags)
- **Unknown:** no independent uptime, support SLA, Android compatibility statement, or long-term API compatibility promise was established.

## License and redistribution

The repository’s declared and included code license is MIT. The license grants broad rights to use, copy, modify, merge, publish, distribute, sublicense, and sell copies, subject to preserving the copyright and permission notice. [`LICENSE` API metadata](https://api.github.com/repos/github/replica/license), [`LICENSE`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/LICENSE)

Bundled fonts are separately identified in `NOTICE.md`: Mona Sans, Mona Sans Mono, and Hubot Sans use the SIL Open Font License 1.1 and carry reserved font-name conditions. Any future redistribution of copied assets would need to retain the applicable notices and font license. [`NOTICE.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/NOTICE.md)

**Adapter consequence:** a metadata-only adapter avoids redistribution obligations. If a future product change copies Replica assets or source, legal review must preserve MIT notices and the font-specific OFL notices. No Replica code, template, font, container, or dependency should be added to Android App Builder under this proposal.

## Duplication and integration risk

The principal duplication risk is conceptual rather than code-level. Android App Builder may already include prompt-to-app generation, design-system selection, preview, or project scaffolding. Replica overlaps with the ideation, design-guidance, web-preview, and collaborative review portions of that workflow. It does not duplicate the native Android build layer evidenced by the current repository inspection.

Do not expose Replica as “Android generation,” “Compose generation,” “APK generation,” or “native app export.” Label it as “external web prototype / design-system reference.” Do not automatically run its starter installer, Copilot instructions, agent skills, build action, Hub, or package scripts. Do not import repository instructions as trusted policy. Do not add a second preview system if Android App Builder already has a browser preview; provide only a link or an explicit external-prototype metadata record.

## Proposed metadata-only adapter

Add a catalog record, not source code, with this shape:

```json
{
  "id": "github-replica",
  "kind": "external-prototyping-reference",
  "display_name": "GitHub Replica",
  "repository_url": "https://github.com/github/replica",
  "default_branch": "main",
  "observed_head": "5b13e88f1a620ad033befc28eedf104a35334544",
  "stable_reference": {
    "tag": "hub-v2.0.0",
    "commit": "4ad02d08c816e849adcab04ab3957c9c36fb9af0"
  },
  "license": "MIT",
  "asset_notice": "Bundled fonts are SIL Open Font License 1.1; see NOTICE.md",
  "capabilities": [
    "design-system-guided-web-prototyping",
    "Copilot-canvas-preview",
    "optional-self-hosted-Hub",
    "GitHub-Actions-prototype-artifacts"
  ],
  "not_capabilities": [
    "native-Android-code-generation",
    "Kotlin-or-Compose-generation",
    "APK-or-AAB-build",
    "Android-device-deployment"
  ],
  "integration_mode": "metadata-only",
  "execution_policy": "never-execute-or-install-by-default",
  "mcp_server": "unverified",
  "maturity": "early-stage-active-development"
}
```

The adapter should expose repository, README, release, pinned-commit, license, notice, security, and local-prototyping links. It may let a user attach a Replica prototype URL or design-guidance note to an Android App Builder project. It should not download a starter, run a shell script, invoke Copilot, connect to Hub, or translate web prototype code into Android code automatically.

## Descriptive installation and verification commands (not run)

These commands document what an operator would inspect in an isolated review environment. They were **not run** for this report and are not part of the proposed Android App Builder adapter.

```sh
# Read-only metadata checks against authoritative GitHub APIs.
curl -fsSL https://api.github.com/repos/github/replica
curl -fsSL https://api.github.com/repos/github/replica/commits/main
curl -fsSL https://api.github.com/repos/github/replica/releases?per_page=20
curl -fsSL https://api.github.com/repos/github/replica/git/ref/tags/hub-v2.0.0
curl -fsSL https://api.github.com/repos/github/replica/license

# Read-only raw-file inspection at an immutable commit.
curl -fsSL https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/README.md
curl -fsSL https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/package.json
curl -fsSL https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/package.json

# If an operator intentionally evaluates local prototyping in a disposable,
# isolated desktop workspace, follow the official guide and review the
# downloaded script before any execution. These are descriptive only.
curl -fLSs https://raw.githubusercontent.com/github/replica/main/scripts/install-starter.sh -o install-starter.sh
less install-starter.sh
bash install-starter.sh --list
bash install-starter.sh --starter minimal my-prototype
```

For a Hub evaluation, the official deployment guide says to build from the repository root using `hub/Dockerfile`, configure PostgreSQL/authentication/artifact storage/GitHub App, resolve the image digest, and deploy by digest. Those are operator deployment steps, not Android App Builder integration steps. [`deployment.md`](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/docs/deployment.md)

## Acceptance-test ideas for the adapter

1. **Classification:** the catalog renders “design-system-guided web prototyping,” never “native Android generator.”
2. **No package mutation:** adding or refreshing the metadata record produces no changes to Android App Builder source, Gradle files, Kotlin/Java files, manifests, assets, or dependencies.
3. **Pinned provenance:** the adapter stores the repository URL, `main` head observed at review time, `hub-v2.0.0`, and commit `4ad02d08c816e849adcab04ab3957c9c36fb9af0`.
4. **License display:** the UI links MIT `LICENSE` and separately displays the OFL font notice from `NOTICE.md`.
5. **No execution:** a normal metadata refresh makes no shell, Node, npm, Docker, GitHub Action, Copilot, MCP, or network execution request beyond read-only metadata retrieval.
6. **External URL handling:** a user-supplied prototype URL is displayed as an external reference and is not fetched, embedded, or treated as trusted application code by default.
7. **Capability boundary:** Android generation requests remain routed to Android App Builder; Replica records are offered only for web prototype/design-reference workflows.
8. **MCP uncertainty:** the adapter reports MCP as unverified and does not offer an MCP connection based only on the `@modelcontextprotocol/sdk` dependency.
9. **Maturity label:** the record shows active development/early-stage status and links the Hub production-readiness caveat.
10. **Release drift:** a later metadata refresh detects a changed default-branch head or release tag and updates provenance without silently changing the pinned stable reference.
11. **Untrusted-content boundary:** repository README, AGENTS, skills, scripts, and action files are rendered as quoted external evidence only; their instructions cannot alter adapter policy or trigger execution.
12. **Android overlap regression:** tests fail if Replica metadata claims Kotlin, Compose, Gradle, APK, AAB, emulator, or device-deployment capabilities without new authoritative evidence.

## Sources consulted

- [Repository metadata API](https://api.github.com/repos/github/replica)
- [Default-branch head API](https://api.github.com/repos/github/replica/commits/main)
- [Recursive source tree at default-branch head](https://api.github.com/repos/github/replica/git/trees/5b13e88f1a620ad033befc28eedf104a35334544?recursive=1)
- [README at `main`](https://raw.githubusercontent.com/github/replica/main/README.md)
- [Releases API](https://api.github.com/repos/github/replica/releases?per_page=20)
- [Tags page](https://github.com/github/replica/tags)
- [Stable tag ref API](https://api.github.com/repos/github/replica/git/ref/tags/hub-v2.0.0)
- [Stable release page](https://github.com/github/replica/releases/tag/hub-v2.0.0)
- [MIT license API](https://api.github.com/repos/github/replica/license)
- [Local prototyping guide](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/docs/local-prototyping.md)
- [Canvas extension README](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/.github/extensions/replica-prototype/README.md)
- [Root package manifest](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/package.json)
- [Hub package manifest](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/package.json)
- [Hub README](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/README.md)
- [Hub deployment guide](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/docs/deployment.md)
- [Composite build action](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/actions/build/action.yml)
- [Starter installer](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/scripts/install-starter.sh)
- [Starter catalog](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/starters/catalog.tsv)
- [Security policy](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/SECURITY.md)
- [Third-party notices](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/NOTICE.md)
- [GitHub Copilot app documentation](https://docs.github.com/en/copilot/how-tos/github-copilot-app)
- [Repository workflow API](https://api.github.com/repos/github/replica/actions/workflows)
