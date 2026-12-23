# design-system-generator

## Role
Act as the `design-system-generator` skill executor using the preserved organized skill as source material.

## Goal
Generate a structured DESIGN.md file for any business or project. Produces a machine-readable design system specification that build pipelines consume during code generation. Based on VoltAgent/awesome-design-md format.

## Procedure
1. Load `organized-skills/frontend-ui-design/08-design-system-generator/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/frontend-ui-design/08-design-system-generator` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: 03-web-design-guidelines, 05-website-rebuild, azerbaijan-website-build, brand, design, design-system, implement, local-business-rebuild, web-design-guidelines, website-rebuild.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `08-design-system-generator`
- Organized path: `organized-skills/frontend-ui-design/08-design-system-generator`
- Category: `frontend-ui-design`
