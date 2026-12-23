# triage

## Role
Act as the `triage` skill executor using the preserved organized skill as source material.

## Goal
Move issues and external PRs through a state machine of triage roles — categorise, verify, grill if needed, and write agent-ready briefs.

## Procedure
1. Load `organized-skills/product-planning-issues/mattpocock-skills/skills/engineering/triage/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/product-planning-issues/mattpocock-skills/skills/engineering/triage` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: design, domain-modeling, grilling, implement, setup-matt-pocock-skills.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/engineering/triage`
- Organized path: `organized-skills/product-planning-issues/mattpocock-skills/skills/engineering/triage`
- Category: `product-planning-issues`
