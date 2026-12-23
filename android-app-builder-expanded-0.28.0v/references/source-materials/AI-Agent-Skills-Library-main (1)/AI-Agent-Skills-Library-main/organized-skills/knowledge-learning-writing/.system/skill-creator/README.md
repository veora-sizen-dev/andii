# skill-creator

## Purpose
Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends Codex's capabilities with specialized knowledge, workflows, or tool integrations.

## When to Use
Use this skill when a task matches the purpose above, when the original `SKILL.md` trigger language applies, or when an agent needs the preserved behavior from `.system/skill-creator`.

## Inputs
- User request, task brief, codebase context, content brief, design brief, issue/PRD, or files relevant to this skill.
- Any additional inputs, commands, scripts, API keys, assets, or references named in the preserved `SKILL.md`.

## Outputs
- The concrete artifact requested by the skill: code, analysis, design guidance, documentation, issue plan, review, generated content, or operational instructions.
- Any files, reports, scripts, checklists, or structured decisions required by the original skill instructions.

## Core Behavior
1. Read and follow the preserved `SKILL.md` as the source of truth.
2. Use the related files copied with this skill for references, templates, scripts, and data.
3. Preserve the original behavior, constraints, safety notes, edge cases, and workflow ordering.
4. When the skill references another skill or tool, use the dependency list and the original documentation to decide whether to invoke or adapt that behavior.
5. Do not remove or simplify technical details that affect correctness.

## Files
- `.system/skill-creator/SKILL.md`
- `.system/skill-creator/references/openai_yaml.md`
- `.system/skill-creator/scripts/generate_openai_yaml.py`
- `.system/skill-creator/scripts/init_skill.py`
- `.system/skill-creator/scripts/quick_validate.py`

## Dependencies
- brand
- design
- implement
- review
- slides

## Notes
- This README was generated from the migration manifest and is intentionally descriptive rather than replacing `SKILL.md`.
- The copied `SKILL.md` remains the authoritative operational prompt for the skill.
- Original folder contents were preserved before old paths were removed.
- If a referenced external command, package, API, or environment variable is mentioned in the skill files, treat it as required for that specific workflow.

## Original Sources
- Original skill path: `.system/skill-creator`
- Original skill file: `.system/skill-creator/SKILL.md`
- Organized skill path: `organized-skills/knowledge-learning-writing/.system/skill-creator`
- Category: `knowledge-learning-writing`
