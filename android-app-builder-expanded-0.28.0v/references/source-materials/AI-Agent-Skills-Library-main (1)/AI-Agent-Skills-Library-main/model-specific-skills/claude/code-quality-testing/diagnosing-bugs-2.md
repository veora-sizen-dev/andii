# diagnosing-bugs

## Role
Act as the `diagnosing-bugs` skill executor using the preserved organized skill as source material.

## Goal
Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.

## Procedure
1. Load `organized-skills/code-quality-testing/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/code-quality-testing/mattpocock-skills/skills/engineering/diagnosing-bugs` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: improve-codebase-architecture, prototype.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/engineering/diagnosing-bugs`
- Organized path: `organized-skills/code-quality-testing/mattpocock-skills/skills/engineering/diagnosing-bugs`
- Category: `code-quality-testing`
