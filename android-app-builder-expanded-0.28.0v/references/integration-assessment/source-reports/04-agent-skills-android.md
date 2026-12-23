# GuillemRoca/agent-skills-android integration assessment

**Decision:** Include this repository only as an optional, metadata-only source of Android engineering workflow guidance. Do not vendor it, execute its shell files, install its plugin, or treat it as an Android application, MCP server, CLI, template, cloud service, or native code generator. It can complement an Android App Builder by improving planning, Compose implementation, testing, security review, and shipping prompts. It does not itself build, package, run, or publish an Android app.

**Assessment date:** 2026-12-12  
**Repository:** [GuillemRoca/agent-skills-android](https://github.com/GuillemRoca/agent-skills-android)  
**Observed default branch:** `main`  
**Observed head:** `68fd141eec5ad2029ae8393e510dbe46dea48c36`  
**Stable comparison release:** `v1.6.0`, resolved to commit `94fee9c5482b5d8df34699590b97b614539cb5dc`

## What the repository is

The repository contains structured Markdown “skills” for AI coding agents. The README claims 30 specialized workflows on `main`, spanning specification, planning, implementation, verification, review, and Play Store shipping. The source tree contains `skills/`, `.claude/commands/`, `agents/`, `references/`, `docs/`, `hooks/`, `scripts/`, a Claude plugin manifest, and GitHub Actions configuration. The GitHub language API reports only Shell source bytes; it does not report Kotlin, Java, Gradle, Android resources, or an Android module. [1] [2] [3]

The content is instructional rather than executable application source. For example, `skills/android-ui-engineering/SKILL.md` contains frontmatter, prose procedures, Kotlin snippets, and verification checklists. It does not contain a Gradle project, Android manifest, source set, resource tree, APK task, or app runtime. [4] [5]

The repository has four distinct content classes:

| Class | Observed content | Integration meaning |
|---|---|---|
| Agent skills | `skills/*/SKILL.md`, with 30 workflows on `main` and 29 at `v1.6.0` | Optional prompt/workflow guidance only |
| Agent personas | `agents/code-reviewer.md`, `test-engineer.md`, and `security-auditor.md` | Optional review-role metadata; not autonomous services |
| Host commands and docs | `.claude/commands/*.md`, `docs/*`, `AGENTS.md`, `README.md` | Host-specific instructions and documentation |
| Executable support | Bash hooks, a Bash validator, and CI shell steps | Not suitable for implicit execution by an App Builder |

There is no MCP server implementation, MCP manifest, HTTP service, daemon, cloud endpoint, package artifact, Android library, or native Android code generator in the inspected tree. The repository's `.claude-plugin/plugin.json` registers only `commands` and `skills`; it has no `version` on current `main`, no dependency list, and no network service configuration. [6]

## Branch head and stable pin

The public GitHub API identifies `main` as the default branch. At the observed snapshot, the repository was public, not archived, not a fork, and MIT licensed. GitHub reported 38 commits, 8 stars, 3 forks, zero open issues, and one listed contributor with 38 contributions. These are useful maturity signals, but they are small-community signals rather than evidence of production adoption. [1] [7] [8]

The current `main` head is `68fd141eec5ad2029ae8393e510dbe46dea48c36`. GitHub reports that commit as verified and describes validator hardening, shared-reference path fixes, and model-neutral skill documentation. The commit is the appropriate immutable pin for current-head evaluation. [2]

The latest observed numbered release is `v1.6.0`, published 2026-07-01. Its annotated tag resolves to commit `94fee9c5482b5d8df34699590b97b614539cb5dc`. The tag object is explicitly reported as unsigned. The v1.6.0 manifest still contains a `version` field, while current `main` intentionally removes it and documents commit-SHA-based updates. This is a material release-model change. [9] [10] [11]

The release history shows active iteration rather than long-established stability. v1.5.1 fixed a duplicate hook-registration regression, and v1.5.2 fixed agent discovery after an incorrect explicit `agents` manifest entry. v1.6.0 added five skills, Android CLI/Navigation 3 material, and a CI skill validator. These fixes are positive maintenance evidence, but they also show that host-loader behavior has changed across recent releases. Pin any adapter to an immutable commit and revalidate before changing it. [9]

**Uncertainty — release freshness:** GitHub metadata is time-sensitive. The latest release and head reported here are the values returned by the public APIs on 2026-12-12. A later publication can change the answer.

## Installation model and supported hosts

The recommended path is a Claude Code plugin installed through a separate marketplace repository, `GuillemRoca/claude-plugins`. The plugin exposes eight slash commands on current `main`: `/spec`, `/constraints`, `/plan`, `/build`, `/code-simplify`, `/test`, `/review`, and `/ship`. The repository also documents copy-based setup for Cursor, Gemini CLI, Windsurf, OpenCode, GitHub Copilot, Kiro IDE, and generic agents that accept Markdown instructions. [3] [12] [13] [14]

The installation model is therefore host-context injection or file copying. It is not a package manager dependency for an Android build. The README tells generic agents to clone the repository and copy skills into a project. That instruction is descriptive installation guidance for a human or agent host; it must not be converted into an automatic App Builder clone or install action. [3]

The repository documents two opt-in hook scripts. `session-start.sh` reads a local skill file and emits a Claude `SessionStart` JSON envelope using `jq`. `simplify-ignore.sh` creates a local cache, rewrites annotated blocks in a target file, hashes content, and later restores it. The README says the plugin does not register these hooks by default because hosts with native skill routing would otherwise create a second router. [12] [15] [16]

**Supported-host classification:** Claude Code is the first-class plugin host. Cursor, Gemini CLI, Windsurf, OpenCode, GitHub Copilot, Kiro, and generic Markdown-capable agents are documented copy/instruction targets. The repository does not claim to be an Android Studio plugin or a Web/Mobile backend. [3] [12] [13] [14]

## Dependencies, manifests, and executable entry points

No Android or JVM dependency manifest was observed. The repository has no `build.gradle`, `settings.gradle`, `pom.xml`, `package.json`, `pyproject.toml`, lockfile, or equivalent runtime dependency declaration in the inspected tree. The plugin manifest declares the content roots `./.claude/commands` and `./skills`, plus metadata such as MIT license and keywords. [6] [5]

The executable surface is limited to repository tooling and optional host hooks:

- `scripts/validate-skills.sh` is a Bash validator. It uses standard shell tools such as `awk`, `grep`, `find`, `sed`, `wc`, and `jq`-style checks in CI. It validates frontmatter, section structure, line caps, reference paths, Markdown links, directory naming, and README/AGENTS skill counts. It does not compile Android code. [17]
- `hooks/session-start.sh` reads `skills/using-agent-skills/SKILL.md` and emits JSON. It requires `jq` when the target host does not provide a fallback path. [15]
- `hooks/simplify-ignore.sh` modifies a user-selected file and writes a cache under `.claude/.simplify-ignore-cache`; it requires Bash, `jq` according to its documentation, and `shasum` or `sha1sum`. [16]
- `hooks/*-test.sh` and the GitHub workflow test these behaviors. They are test/validation entry points, not application runtime entry points. [18]

The CI workflow runs `actions/checkout@v6`, globally installs `@anthropic-ai/claude-code` with npm, invokes `claude plugin validate .`, runs the repository validator, and runs the session-start hook test. That behavior is confined to GitHub-hosted CI. An App Builder adapter must not reproduce the install or execution steps implicitly. [18]

**Security posture — observed strengths:** the current plugin manifest does not register hooks; the documentation warns against double routers; the validator checks structural and link consistency; CI validates the plugin manifest and hook envelope; and the latest head commit is GitHub-signature verified. [2] [6] [15] [17] [18]

**Security posture — observed risks:** Markdown skills are instructions that can influence an agent, so they remain untrusted input for the App Builder. The optional hooks can read and write local files. The CI installs a third-party CLI from npm. The repository does not provide a signed package artifact or a dependency lockfile. The v1.6.0 annotated tag is unsigned. None of these observations proves malicious behavior; they define why the adapter must use allowlisted metadata and never execute repository content.

## License and redistribution terms

GitHub identifies the repository as MIT licensed, and `LICENSE` grants permission to use, copy, modify, merge, publish, distribute, sublicense, and sell the software, subject to retaining the copyright and permission notices. The copyright line is `Copyright (c) 2026 Guillem Roca`. The license disclaims warranty and liability. [1] [19]

Redistribution of copied skill text is legally simpler under MIT than under a copyleft license, but the adapter should still preserve the license notice and source attribution. The repository also credits `addyosmani/agent-skills` as a source. The observed repository license does not itself grant rights to remove third-party notices that may apply to adapted material. [3] [19]

**Uncertainty — contribution provenance:** the inspected files identify the upstream project and MIT license, but a full per-file provenance audit was not performed. Do not redistribute copied text as if it were newly authored by the App Builder. Prefer linking to a pinned source and storing only metadata plus small, clearly attributed excerpts if excerpts are required.

## Android App Builder overlap and duplication risk

The overlap is in workflow policy, not implementation. The repository covers Android architecture choices, Compose UI, data persistence, background work, testing, accessibility, debugging, performance, security, CI/CD, observability, and Play Store shipping. An Android App Builder may already contain equivalent templates, prompt policies, validators, or release checks.

The highest duplication risk is prompt-context duplication. Loading all 30 skills at once would repeat architecture, UI, testing, security, and shipping guidance that a builder may already inject. The repository itself recommends contextual loading and warns against a second router. The adapter should select a small subset by task intent and record which skill IDs were selected. [12]

The second risk is version drift. The repository includes forward-looking Android and Android CLI claims, while its own source-driven-development skill says framework decisions must be checked against official Android documentation. The adapter should not treat skill text as authoritative API documentation. For generated Android code, official Android documentation and the App Builder's pinned toolchain should remain authoritative. [20]

The third risk is instruction collision. The repository recommends patterns such as Compose, Material 3, Navigation 3, MVVM/MVI, Hilt, Room, and specific testing approaches. Those defaults may conflict with an existing App Builder architecture, supported min/target SDK, or approved dependency policy. The adapter must expose the skill as advisory context and preserve the builder's project constraints as higher-priority metadata.

## Proposed metadata-only integration adapter

Add a registry record, not repository code or copied executable content. A suitable record is:

```json
{
  "id": "guillemroca-agent-skills-android",
  "kind": "external-agent-skill-source",
  "repo": "GuillemRoca/agent-skills-android",
  "source_url": "https://github.com/GuillemRoca/agent-skills-android",
  "license": "MIT",
  "default_branch": "main",
  "current_head": "68fd141eec5ad2029ae8393e510dbe46dea48c36",
  "stable_release": "v1.6.0",
  "stable_commit": "94fee9c5482b5d8df34699590b97b614539cb5dc",
  "content_types": ["markdown-agent-skills", "markdown-personas", "markdown-docs"],
  "executable_types": ["bash-hooks", "bash-validator", "github-actions-ci"],
  "runtime": "none",
  "mcp_server": false,
  "native_android_generator": false,
  "cloud_service": false,
  "install_policy": "never-auto-install",
  "execution_policy": "never-execute-repository-content",
  "allowed_skill_ids": [
    "android-ui-engineering",
    "android-architecture",
    "android-device-testing",
    "android-accessibility",
    "security-and-hardening",
    "shipping-and-launch"
  ],
  "selection_policy": "task-intent allowlist; advisory context only",
  "attribution": "Retain MIT notice and source URL when redistributing excerpts"
}
```

The adapter should fetch or display only the pinned raw Markdown needed for a selected task, after verifying the expected commit and file path. It should strip executable instructions, hooks, CI commands, clone/install commands, and model-specific routing from the context unless a human explicitly requests a review of those files. It should never add the repository to an Android Gradle build, never copy hooks into the project, and never run `claude`, `npm`, `git`, `bash`, `jq`, or any script from the source.

Recommended selection mapping:

- Compose or Material UI work → `android-ui-engineering`.
- Architecture decisions → `android-architecture`.
- Device or end-to-end testing → `android-device-testing` or `android-e2e-verification`.
- Accessibility review → `android-accessibility`.
- Security-sensitive changes → `security-and-hardening`.
- Release readiness → `shipping-and-launch`.

Before injecting any selected skill, the App Builder should attach a conflict rule: the current project toolchain, package policy, generated architecture, and user requirements override the skill's examples and defaults. The adapter should cite the pinned raw URL in internal provenance metadata and show the repository/license attribution in any user-visible copied excerpt.

## Descriptive installation and verification commands

The following commands are documentation for a human reviewer or isolated validation environment. They were not run for this assessment and must not be executed automatically by the App Builder.

### Inspect current head without installing dependencies

```bash
curl -fsSL https://api.github.com/repos/GuillemRoca/agent-skills-android/commits/main
curl -fsSL https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/68fd141eec5ad2029ae8393e510dbe46dea48c36/.claude-plugin/plugin.json
curl -fsSL https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/68fd141eec5ad2029ae8393e510dbe46dea48c36/LICENSE
```

### Inspect the stable pin

```bash
curl -fsSL https://api.github.com/repos/GuillemRoca/agent-skills-android/git/commits/94fee9c5482b5d8df34699590b97b614539cb5dc
curl -fsSL https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/94fee9c5482b5d8df34699590b97b614539cb5dc/README.md
```

### Verify a metadata adapter record

```bash
# Descriptive example: compare stored commit and license fields with the API response.
python3 tools/check_external_source_metadata.py \
  --record integrations/sources/guillemroca-agent-skills-android.json \
  --expected-repo GuillemRoca/agent-skills-android \
  --expected-commit 68fd141eec5ad2029ae8393e510dbe46dea48c36 \
  --expected-license MIT
```

### Validate selected Markdown only in an isolated, non-executing checker

```bash
# Descriptive example: parse frontmatter, links, and allowlisted paths only.
python3 tools/check_external_markdown_source.py \
  --url https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/68fd141eec5ad2029ae8393e510dbe46dea48c36/skills/android-ui-engineering/SKILL.md \
  --sha256 EXPECTED_SHA256 \
  --no-exec --allow-path skills/android-ui-engineering/SKILL.md
```

Do not use the repository's own `scripts/validate-skills.sh` as an App Builder runtime dependency. It is a source-repository validator and running it would execute untrusted shell content.

## Acceptance-test ideas

1. **Classification:** Given the repository metadata and tree, the adapter classifies it as Markdown agent skills with optional Bash tooling, not an Android project, MCP server, CLI, template, or cloud service.
2. **Pin enforcement:** A record pinned to `68fd141eec5ad2029ae8393e510dbe46dea48c36` rejects changed content, a floating `main` URL, or a mismatched repository owner/name.
3. **Stable-pin support:** The adapter resolves `v1.6.0` to `94fee9c5482b5d8df34699590b97b614539cb5dc` and records that the annotated tag is unsigned.
4. **Allowlist:** A Compose request selects `android-ui-engineering`; it does not load all 30 skills, hooks, CI files, or `AGENTS.md` instructions.
5. **No execution:** During source ingestion, no subprocess is spawned and no repository shell file is invoked, even when a selected Markdown file contains fenced shell commands.
6. **No build contamination:** An Android project generated with the adapter has no new Gradle dependency, plugin, source file, hook, or copied repository directory attributable to this source.
7. **Conflict precedence:** A project constraint such as “use the existing navigation library” overrides the skill's Navigation 3 example and is preserved in generated output.
8. **Attribution:** Any copied excerpt retains the MIT notice or an attribution link to the pinned source and does not imply ownership by the App Builder.
9. **Host neutrality:** The adapter does not attempt Claude marketplace, npm, Git clone, Cursor, Gemini, Copilot, or Kiro installation unless a separate, explicit human workflow requests documentation of that host.
10. **Version drift review:** A source update changes the stored head or skill count and causes a review rather than silently changing generated behavior.
11. **Security boundary:** A skill mentioning secrets, hooks, or file modification is surfaced as advisory text with a warning, not converted into an executable action.
12. **Output quality:** For a Compose task, generated code is checked against the App Builder's official Android-doc policy and project versions rather than accepting the repository's examples as version authority.

## Recommendation

Integrate as a pinned, allowlisted, advisory metadata source. Use it to enrich Android App Builder planning and review prompts where the project lacks equivalent guidance. Do not duplicate its full skill corpus, do not auto-install its Claude plugin, and do not execute its hooks, validator, or CI commands. Reassess after a deliberate pin update and a source-level review.

## References

[1]: https://api.github.com/repos/GuillemRoca/agent-skills-android "GitHub repository metadata"
[2]: https://api.github.com/repos/GuillemRoca/agent-skills-android/commits?sha=main&per_page=10 "GitHub default-branch commit history"
[3]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/README.md "Repository README at main"
[4]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/skills/android-ui-engineering/SKILL.md "Representative Android UI skill"
[5]: https://api.github.com/repos/GuillemRoca/agent-skills-android/git/trees/main?recursive=1 "Default-branch recursive source tree"
[6]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/.claude-plugin/plugin.json "Current Claude plugin manifest"
[7]: https://api.github.com/repos/GuillemRoca/agent-skills-android/contributors?per_page=10 "GitHub contributors metadata"
[8]: https://api.github.com/repos/GuillemRoca/agent-skills-android/languages "GitHub language breakdown"
[9]: https://api.github.com/repos/GuillemRoca/agent-skills-android/releases?per_page=20 "GitHub release history"
[10]: https://api.github.com/repos/GuillemRoca/agent-skills-android/git/ref/tags/v1.6.0 "v1.6.0 tag reference"
[11]: https://api.github.com/repos/GuillemRoca/agent-skills-android/git/tags/ce5771251fcde4a8bbafdb7c3a9772913454b46b "v1.6.0 annotated tag object"
[12]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/docs/getting-started.md "Getting-started and hook documentation"
[13]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/docs/cursor-setup.md "Cursor setup documentation"
[14]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/docs/gemini-cli-setup.md "Gemini CLI setup documentation"
[15]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/hooks/session-start.sh "Session-start hook source"
[16]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/hooks/simplify-ignore.sh "Simplify-ignore hook source"
[17]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/scripts/validate-skills.sh "Skill validator source"
[18]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/.github/workflows/test-plugin-install.yml "GitHub Actions validation workflow"
[19]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/LICENSE "MIT license text"
[20]: https://raw.githubusercontent.com/GuillemRoca/agent-skills-android/main/skills/source-driven-development/SKILL.md "Source-driven-development skill"
