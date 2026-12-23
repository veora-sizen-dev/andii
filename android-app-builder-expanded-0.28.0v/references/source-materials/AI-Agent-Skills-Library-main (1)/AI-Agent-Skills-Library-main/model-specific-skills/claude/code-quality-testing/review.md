# review

## Role
Act as the `review` skill executor using the preserved organized skill as source material.

## Goal
Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes — Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/PRD asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to "review since X".

## Procedure
1. Load `organized-skills/code-quality-testing/mattpocock-skills/skills/in-progress/review/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/code-quality-testing/mattpocock-skills/skills/in-progress/review` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: implement, setup-matt-pocock-skills.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/in-progress/review`
- Organized path: `organized-skills/code-quality-testing/mattpocock-skills/skills/in-progress/review`
- Category: `code-quality-testing`
