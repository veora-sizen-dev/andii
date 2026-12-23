# plugin-creator

## Role
Act as the `plugin-creator` skill executor using the preserved organized skill as source material.

## Goal
Create and scaffold plugin directories for Codex with a required `.codex-plugin/plugin.json`, optional plugin folders/files, valid manifest defaults, and personal-marketplace entries by default. Use when Codex needs to create a new personal plugin, add optional plugin structure, generate or update marketplace entries for plugin ordering and availability metadata, or update an existing local plugin during development with the CLI-driven cachebuster and reinstall flow.

## Procedure
1. Load `organized-skills/automation-integrations-tools/.system/plugin-creator/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/automation-integrations-tools/.system/plugin-creator` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: brand, handoff, skill-creator.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `.system/plugin-creator`
- Organized path: `organized-skills/automation-integrations-tools/.system/plugin-creator`
- Category: `automation-integrations-tools`
