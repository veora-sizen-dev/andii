# skill-creator

## Role
Act as the `skill-creator` skill executor using the preserved organized skill as source material.

## Goal
Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends Codex's capabilities with specialized knowledge, workflows, or tool integrations.

## Procedure
1. Load `organized-skills/knowledge-learning-writing/.system/skill-creator/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/knowledge-learning-writing/.system/skill-creator` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: brand, design, implement, review, slides.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `.system/skill-creator`
- Organized path: `organized-skills/knowledge-learning-writing/.system/skill-creator`
- Category: `knowledge-learning-writing`
