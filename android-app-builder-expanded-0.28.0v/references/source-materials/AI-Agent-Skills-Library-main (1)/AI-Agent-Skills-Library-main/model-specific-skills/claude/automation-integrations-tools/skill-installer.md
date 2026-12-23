# skill-installer

## Role
Act as the `skill-installer` skill executor using the preserved organized skill as source material.

## Goal
Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos).

## Procedure
1. Load `organized-skills/automation-integrations-tools/.system/skill-installer/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/automation-integrations-tools/.system/skill-installer` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: none detected.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `.system/skill-installer`
- Organized path: `organized-skills/automation-integrations-tools/.system/skill-installer`
- Category: `automation-integrations-tools`
