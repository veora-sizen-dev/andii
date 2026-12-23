# Research Report

## Verified catalog files

The six substantive Markdown catalogs in `/home/ubuntu/work/android-saas-fullstack/references/` were verified to exist:

- `ai-agent-layer.md`
- `backend.md`
- `connectors.md`
- `database.md`
- `devops-qa.md`
- `frontend-ui-ux.md`

`api_reference.md` also exists in the directory, but its contents identify it as a placeholder for detailed reference documentation; it is not included among the six generated catalogs.

## Exact counts and notes

### `ai-agent-layer.md`

- Exact catalog count: **44 verified URLs**.
- Directly returned GitHub star/license metadata: **22 rows**.
- Directly verified install counts: **0**.
- Rejected candidate: `https://github.com/alibaba/agentbay-sdk` returned a non-success response and was excluded from the verified count.
- Unverified notes: GitHub API rate limiting affected **23 metadata lookups**; affected fields remain `UNVERIFIED`. No public install-count field was directly verified for any row, so every install count is `UNVERIFIED`. Supported-agent compatibility is `UNVERIFIED` for every row. Generic model and framework repositories are not automatically installable `SKILL.md` packs, so their install commands remain `UNVERIFIED`.

### `backend.md`

- Exact catalog count: **48 directly URL-verified entries**.
- Rejected/unverified notes: GitHub API responses returning 403 did not invalidate repository URLs; only metadata fields were marked `UNVERIFIED`. Install counts were not reported because direct repository pages and GitHub metadata do not expose a consistent skills.sh install count; they are `UNVERIFIED`, not inferred from stars. Supported-agent claims are `UNVERIFIED` unless the repository README explicitly named agents. Marketplace-only pages such as skills.sh and skills-hub.ai were not counted as repository entries.
- No repository was cloned, installed, or run, as stated by the catalog.

### `connectors.md`

- Exact catalog count: **51 entries**.
- Rejected candidate: `https://www.npmjs.com/package/skills` returned HTTP 403 and did not resolve as 2xx/3xx.
- Unverified notes: Install counts were not consistently exposed and are `UNVERIFIED`. Exact supported-agent matrices are `UNVERIFIED` for most individual repositories. Last-commit dates are `UNVERIFIED` for non-GitHub sources. The catalog includes discovery/catalog pages as well as executable repositories; catalog pages are indexes only and are not installable artifacts.

### `database.md`

- Exact catalog count: **68 resolving links**.
- Directly verified install counts stated in the catalog: Mysql **9.5K installs**; Neon Postgres **327.2K installs**.
- Other install-count fields are `UNVERIFIED` unless stated otherwise in the catalog. Generic database libraries and samples are labeled as repositories, not agent skills; their `npx skills add` commands are `UNVERIFIED` unless their own documentation confirms the command.
- Rejected/unverified notes: Entries with HTTP errors were excluded from the catalog. `UNVERIFIED` marks metadata not exposed by the fetched page or unauthenticated API response; it is not an assertion that the field is absent. No credentials, paid services, package installs, repository clones, or destructive actions were used.

### `devops-qa.md`

- Exact catalog count: **47 verified repository links**.
- Install counts were not exposed by the GitHub API and are `UNVERIFIED` rather than estimated.
- Rejected/unavailable candidates: `gradle/gradle`, `robolectric/robolectric`, `mockk/mockk`, `kotest/kotest`, `detekt/detekt`, `spotbugs/spotbugs`, `SonarSource/sonarqube`, `semgrep/semgrep`, `ossf/scorecard`, `github/dependency-review-action`, `google/osv-scanner`, `dependabot/dependabot-core`, `actions/runner`, `Triple-T/gradle-play-publisher`, `GoogleCloudPlatform/cloud-builders`, `aquasecurity/trivy-action`, `slsa-framework/slsa-github-generator`, `sigstore/cosign`, and `gitlab-org/gitlab-runner` were not included because the repository endpoint did not return a usable successful response in this session (403, 404, or 401). Their stars, license, and last-commit fields are `UNVERIFIED` and are not included in the count.
- Additional unverified note: seed-directory registry pages such as skills.sh and skills-hub.ai were not counted as repository entries because per-skill install counts and repository metadata could not be directly verified with a stable skill API response.

### `frontend-ui-ux.md`

- Exact catalog count stated by the catalog: **41 resolved entries**.
- Rejected candidate: `https://github.com/BreakZero/Compose-Agent-Skill` returned HTTP 404 and is excluded from the 41-entry catalog.
- Unverified notes: `UNVERIFIED` means the directly opened source did not expose that field; it is not an estimate. Most skills.sh pages did not expose a directly verifiable install count, so those fields remain `UNVERIFIED`. No standalone Material 3-only agent skill exposed verified metrics in this pass. Repository-specific selectors remain `UNVERIFIED` unless directly documented. Individual accessibility audit status is `UNVERIFIED` unless exposed by the page.
