# request-refactor-plan

## Role
Act as the `request-refactor-plan` skill executor using the preserved organized skill as source material.

## Goal
Create a detailed refactor plan with tiny commits via user interview, then file it as a GitHub issue. Use when user wants to plan a refactor, create a refactoring RFC, or break a refactor into safe incremental steps.

## Procedure
1. Load `organized-skills/code-quality-testing/mattpocock-skills/skills/deprecated/request-refactor-plan/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/code-quality-testing/mattpocock-skills/skills/deprecated/request-refactor-plan` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: implement.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/deprecated/request-refactor-plan`
- Organized path: `organized-skills/code-quality-testing/mattpocock-skills/skills/deprecated/request-refactor-plan`
- Category: `code-quality-testing`
