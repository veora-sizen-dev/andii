# skill-installer

Use this skill to: Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos).

Inputs: user request, project context, and files under `organized-skills/automation-integrations-tools/.system/skill-installer`.
Outputs: the artifact requested by the skill and a concise validation summary.

Steps:
1. Read `organized-skills/automation-integrations-tools/.system/skill-installer/SKILL.md`.
2. Use important files: `SKILL.md`, `github_utils.py`, `install-skill-from-github.py`, `list-skills.py`.
3. Apply detected dependencies: none detected.
4. Execute the preserved workflow and produce the requested output.

Rules:
- Keep all original constraints and edge cases.
- Do not summarize away technical details.
- Report assumptions and validation.

## Source Mapping
- Original path: `.system/skill-installer`
- Organized path: `organized-skills/automation-integrations-tools/.system/skill-installer`
- Category: `automation-integrations-tools`
