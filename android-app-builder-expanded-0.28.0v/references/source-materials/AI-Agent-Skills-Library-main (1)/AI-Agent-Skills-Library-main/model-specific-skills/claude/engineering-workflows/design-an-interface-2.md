# design-an-interface

## Role
Act as the `design-an-interface` skill executor using the preserved organized skill as source material.

## Goal
Generate multiple radically different interface designs for a module using parallel sub-agents. Use when user wants to design an API, explore interface options, compare module shapes, or mentions "design it twice".

## Procedure
1. Load `organized-skills/engineering-workflows/mattpocock-skills/skills/deprecated/design-an-interface/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/engineering-workflows/mattpocock-skills/skills/deprecated/design-an-interface` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: design, implement.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/deprecated/design-an-interface`
- Organized path: `organized-skills/engineering-workflows/mattpocock-skills/skills/deprecated/design-an-interface`
- Category: `engineering-workflows`
