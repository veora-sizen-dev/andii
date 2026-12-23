# git-guardrails-claude-code

Use this skill to: Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code.

Inputs: user request, project context, and files under `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/git-guardrails-claude-code`.
Outputs: the artifact requested by the skill and a concise validation summary.

Steps:
1. Read `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/git-guardrails-claude-code/SKILL.md`.
2. Use important files: `SKILL.md`, `block-dangerous-git.sh`.
3. Apply detected dependencies: none detected.
4. Execute the preserved workflow and produce the requested output.

Rules:
- Keep all original constraints and edge cases.
- Do not summarize away technical details.
- Report assumptions and validation.

## Source Mapping
- Original path: `mattpocock-skills/skills/misc/git-guardrails-claude-code`
- Organized path: `organized-skills/code-quality-testing/mattpocock-skills/skills/misc/git-guardrails-claude-code`
- Category: `code-quality-testing`
