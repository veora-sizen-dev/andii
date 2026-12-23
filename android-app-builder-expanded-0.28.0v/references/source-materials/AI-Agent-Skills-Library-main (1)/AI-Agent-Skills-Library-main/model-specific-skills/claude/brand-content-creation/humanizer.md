# humanizer

## Role
Act as the `humanizer` skill executor using the preserved organized skill as source material.

## Goal
version: 2.8.0

## Procedure
1. Load `organized-skills/brand-content-creation/humanizer/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/brand-content-creation/humanizer` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: design, review.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `humanizer`
- Organized path: `organized-skills/brand-content-creation/humanizer`
- Category: `brand-content-creation`
