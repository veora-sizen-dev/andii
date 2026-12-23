# GitHub Replica review addendum — 2026-12-12

## Reviewed source

- Canonical repository: <https://github.com/github/replica>
- Stable bridge pin retained: `hub-v2.0.0` / `4ad02d08c816e849adcab04ab3957c9c36fb9af0`
- Current documentation/source review head: `5b13e88f1a620ad033befc28eedf104a35334544`

The reviewed README describes five parts: Starter, Copilot canvas extension, optional Replica Hub, GitHub build action, and Replica learning preview. It explicitly frames Replica as an interactive prototyping tool guided by a team's design system and says the team still decides what should ship and how to build it. Replica is therefore a design/prototype input, not a native Android or Jetpack Compose generator.

## Source-tree and executable classification

| Area | Classification | Bridge treatment |
|---|---|---|
| `starters/` and `scripts/install-starter.sh` | React prototype starters and shell installer | Descriptive fallback only; never auto-run |
| `.github/extensions/replica-prototype/` | Copilot canvas extension and local preview controls | External host capability; not bundled or invoked |
| `hub/` | TypeScript/Express/React optional shared service | Independently installable operator service; metadata only |
| `actions/build/` | GitHub composite action for prototype artifacts/screenshots | External CI capability; not an Android build action |
| `packages/learning/` | Preview learning workflow | Not required by this bridge; no automatic activation |
| `package.json` | Root formatting/setup metadata; Node engine `^24.15.0 || ^26.0.0` observed at review head | Record prerequisite only; do not install |
| `hub/Dockerfile`, deployment docs | Containerized Hub deployment | Requires operator-managed PostgreSQL, auth, artifact storage, GitHub App, and digest deployment |
| MCP SDK references | Dependency/SDK references may exist | Standalone Replica MCP server remains unverified; do not register one |

## Installation requirements

Local prototyping requires the GitHub Copilot app and sign-in, Git with user identity configured, Node.js/npm matching the selected starter, Bash, curl, tar, and `lsof` on macOS/Linux. Native Windows uses Git Bash and built-in `netstat`/PowerShell paths with documented limitations. Local prototyping does not require Hub, Docker, a domain, GitHub repository access, or GitHub CLI for the initial starter trial. GitHub CLI is later used for push or Hub connection workflows.

Hub is optional. Its current deployment guidance describes a container built from `hub/Dockerfile`, published and deployed by immutable image digest. Required operator-managed dependencies include PostgreSQL, authentication, artifact storage, a connected GitHub App, and configured origins/secrets. Public sharing and separate decision-model services are explicit opt-ins. The bridge never connects to Hub.

## License and notices

Replica code is MIT-licensed. `NOTICE.md` identifies Mona Sans, Mona Sans Mono, and Hubot Sans as SIL Open Font License 1.1 fonts with copyright notices and reserved font names. This package stores no Replica fonts, source, starter, binary, Docker image, or CI action. Any future redistribution of upstream assets requires retaining the applicable notices and reviewing OFL reserved-name conditions.

## Security and privacy posture

Replica documentation warns against credentials and real customer data in prototype repositories. Learning data is stored under `.replica/learning/` only after approval. Hub stores users, repository access, prototype metadata, imported Build artifacts, reviews, and activity when configured. Canvas/Hub connections use private credentials and explicit pairing/revocation flows. The bridge therefore accepts only neutral metadata, synthetic fixture data, or explicitly user-supplied references; it does not fetch URLs, persist credentials, import screenshots automatically, or process production data by default.

## Bridge decision

Use `references/integration-assessment/replica-bridge/replica-to-compose-contract.json` and `scripts/replica_bridge/extract_design_contract.py` as a narrow, offline, metadata-only adapter. It maps design roles and review annotations to existing Compose token/component names, preserves local authority, marks unknowns for review, and can be disabled without affecting Android App Builder generation.

## Official evidence links

- [Replica README at review head](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/README.md)
- [Local prototyping guide](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/docs/local-prototyping.md)
- [Prototype canvas documentation](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/docs/prototype-canvas.md)
- [Hub deployment guide](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/hub/docs/deployment.md)
- [Root package manifest](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/package.json)
- [Third-party notices](https://raw.githubusercontent.com/github/replica/5b13e88f1a620ad033befc28eedf104a35334544/NOTICE.md)
- [Existing integration assessment](../source-reports/02-github-replica.md)
