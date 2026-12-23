# skill-creator

Use this skill to: Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends Codex's capabilities with specialized knowledge, workflows, or tool integrations.

Inputs: user request, project context, and files under `organized-skills/knowledge-learning-writing/.system/skill-creator`.
Outputs: the artifact requested by the skill and a concise validation summary.

Steps:
1. Read `organized-skills/knowledge-learning-writing/.system/skill-creator/SKILL.md`.
2. Use important files: `SKILL.md`, `openai_yaml.md`, `generate_openai_yaml.py`, `init_skill.py`, `quick_validate.py`.
3. Apply detected dependencies: brand, design, implement, review, slides.
4. Execute the preserved workflow and produce the requested output.

Rules:
- Keep all original constraints and edge cases.
- Do not summarize away technical details.
- Report assumptions and validation.

## Source Mapping
- Original path: `.system/skill-creator`
- Organized path: `organized-skills/knowledge-learning-writing/.system/skill-creator`
- Category: `knowledge-learning-writing`
