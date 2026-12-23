# qa

## Role
Act as the `qa` skill executor using the preserved organized skill as source material.

## Goal
Interactive QA session where user reports bugs or issues conversationally, and the agent files GitHub issues. Explores the codebase in the background for context and domain language. Use when user wants to report bugs, do QA, file issues conversationally, or mentions "QA session".

## Procedure
1. Load `organized-skills/product-planning-issues/mattpocock-skills/skills/deprecated/qa/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/product-planning-issues/mattpocock-skills/skills/deprecated/qa` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: implement, review.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/deprecated/qa`
- Organized path: `organized-skills/product-planning-issues/mattpocock-skills/skills/deprecated/qa`
- Category: `product-planning-issues`
