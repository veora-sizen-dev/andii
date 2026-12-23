# git-guardrails-claude-code

## Role
Act as the `git-guardrails-claude-code` skill executor using the preserved organized skill as source material.

## Goal
Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code.

## Procedure
1. Load `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/git-guardrails-claude-code/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/git-guardrails-claude-code` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: none detected.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/misc/git-guardrails-claude-code`
- Organized path: `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/git-guardrails-claude-code`
- Category: `code-quality-testing`
