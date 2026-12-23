# codebase-design

## Role
Act as the `codebase-design` skill executor using the preserved organized skill as source material.

## Goal
Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary.

## Procedure
1. Load `organized-skills/engineering-workflows/mattpocock-skills/skills/engineering/codebase-design/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/engineering-workflows/mattpocock-skills/skills/engineering/codebase-design` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: design, implement.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/engineering/codebase-design`
- Organized path: `organized-skills/engineering-workflows/mattpocock-skills/skills/engineering/codebase-design`
- Category: `engineering-workflows`
