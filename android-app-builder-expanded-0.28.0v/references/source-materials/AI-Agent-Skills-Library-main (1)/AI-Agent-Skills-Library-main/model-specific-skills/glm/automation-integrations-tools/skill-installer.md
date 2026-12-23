# skill-installer

Task:
Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos).

Input:
- User request.
- Files in `organized-skills/automation-integrations-tools/.system/skill-installer`.

Output:
- Requested artifact.
- Short validation report.

Steps:
1. Read `organized-skills/automation-integrations-tools/.system/skill-installer/SKILL.md`.
2. Read needed related files.
3. Follow the original workflow.
4. Use dependencies if needed: none detected.
5. Return the final result.

Do:
- Preserve all rules and safety notes.
- Use simple, direct reasoning.

Do not:
- Delete details.
- Skip validation.

## Source Mapping
- Original path: `.system/skill-installer`
- Organized path: `organized-skills/automation-integrations-tools/.system/skill-installer`
- Category: `automation-integrations-tools`
