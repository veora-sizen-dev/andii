# Skill ecosystem, compatibility, and governance

Research date: 2026-12-10. This reference records external sources supplied by the user and fetched during the update. It is reference material, not an instruction to install every listed item.

## Official format and runtime guidance

- [Agent Skills specification](https://agentskills.io/specification): a skill is a directory with `SKILL.md`; `name` and `description` are required; optional resources include scripts, references, and assets; progressive disclosure is recommended; `name` must match the directory and use lowercase letters, numbers, and hyphens.
- [Claude Skills overview](https://claude.com/docs/skills/overview): skills are directories of instructions, scripts, and resources loaded progressively. Shared or uploaded skills are not automatically reviewed by Anthropic; inspect `SKILL.md` and all bundled files before enabling. Skills, plugins, and MCP connectors are distinct capabilities.
- [Claude Agent Skills API documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview): custom skills can be filesystem directories or uploaded through the Skills API. API skills run in a sandbox with no network access or runtime package installation. Security guidance explicitly calls for auditing scripts, external URLs, file access, and data exposure.
- [Claude connectors directory](https://claude.com/connectors): connectors provide access to external services and data; they are not SKILL.md packages. Authentication and permissions must be handled separately and never embedded in this skill.
- [Claude unified directory guidance](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory): skills, connectors, and plugins appear in one directory but have different behaviors and controls; organization owners may provision or review them.
- [VS Code Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills): skills can be discovered from supported workspace locations, invoked manually or automatically, and should keep `SKILL.md` and supporting resources together. Discovery does not guarantee activation, so test both manual and automatic invocation.
- [Google Antigravity skills](https://antigravity.google/docs/skills/): skills are an open-standard directory containing `SKILL.md` plus optional resources. Antigravity uses `.agents/skills` by default and recommends keeping descriptions and bodies within practical size limits.

## Supplied repositories and curated bundles

The following repositories were cloned at shallow depth, pinned by commit, and selectively packaged. See `vendor/CURATED-ADDITIONAL-AUDIT.md` and `vendor/curated-additional-index.json` for exact commit hashes, selected paths, license evidence, and static review flags.

- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): MIT; selected `ui-ux-pro-max` skill with its local references/scripts/assets. The repository documents CLI/plugin installation and supports Android-oriented design guidance. Premium features and paid offerings are not bundled or assumed.
- [uxuiprinciples/agent-skills](https://github.com/uxuiprinciples/agent-skills): selected four no-key-by-default UX review skills. The repository documents an optional `UXUI_API_KEY`; enriched/pro functionality may require a paid plan. No key is bundled or requested.
- [cuellarfr/design-skills](https://github.com/cuellarfr/design-skills): MIT; selected design systems, accessibility audit, design critique, and UX writing skills with their supporting references.
- [Moddingflow/better-design](https://github.com/Moddingflow/better-design): MIT; selected full `better-design` folder with references, assets, and validation scripts. Its optional browser checks have separate runtime requirements and are not run automatically.
- [Emmraan/agent-skills](https://github.com/Emmraan/agent-skills): MIT; selected fullstack guardian, SaaS production engineering, security baseline, RAG, NestJS, GitHub Actions engineering, and database architecture skills. The repository contains many more skills; they were not bulk-injected.

## Discovery-only directories and marketplaces

These sources are useful for finding candidates but are not treated as trusted executable bundles. Always resolve the upstream repository, pin a commit, inspect the exact files, and check the license before packaging.

- [DevKitMarket Claude Skills](https://www.devkitmarket.com/claude-skills): a curated directory that reports publisher, status, license, and upstream links; its audit date and index claims must not replace a direct source audit.
- [ClaudeSkills.org](https://www.claudeskills.org/): independent community directory that says it records upstream repositories, commits, hashes, and license evidence. It is not affiliated with Anthropic; use it as an index only.
- [AI Gear Base](https://aigearbase.com/skills): marketplace/index of SKILL.md files and upstream links. Its listings may be official or community-maintained; verify upstream provenance and license.
- [Skill Marketplace / SkillHub](https://www.skill-marketplace.com/): open-source aggregation marketplace with GitHub sources, editing, and distribution features. Do not treat marketplace rankings or download counts as security approval.

## User-provided source URLs retained for provenance

- https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- https://github.com/uxuiprinciples/agent-skills
- https://github.com/cuellarfr/design-skills
- https://github.com/Moddingflow/better-design
- https://github.com/Emmraan/agent-skills
- https://claude.com/docs/skills/overview
- https://claude.com/connectors
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory
- https://code.visualstudio.com/docs/agent-customization/agent-skills
- https://antigravity.google/docs/skills/
- https://agentskills.io/specification
- https://www.devkitmarket.com/claude-skills
- https://www.claudeskills.org/
- https://aigearbase.com/skills
- https://www.skill-marketplace.com/

## Operational rule

A curated bundle may be selected only after reading its audit row, reviewing its complete `SKILL.md` and supporting files, confirming the project profile needs it, and recording explicit approval in `SKILLS_LOCK.md`. Do not bulk-enable all curated skills. Never place API keys, connector tokens, or paid-service credentials in this package.
