# plugin-creator

## Purpose
Create and scaffold plugin directories for Codex with a required `.codex-plugin/plugin.json`, optional plugin folders/files, valid manifest defaults, and personal-marketplace entries by default. Use when Codex needs to create a new personal plugin, add optional plugin structure, generate or update marketplace entries for plugin ordering and availability metadata, or update an existing local plugin during development with the CLI-driven cachebuster and reinstall flow.

## When to Use
Use this skill when a task matches the purpose above, when the original `SKILL.md` trigger language applies, or when an agent needs the preserved behavior from `.system/plugin-creator`.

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
- `.system/plugin-creator/SKILL.md`
- `.system/plugin-creator/references/installing-and-updating.md`
- `.system/plugin-creator/references/plugin-json-spec.md`
- `.system/plugin-creator/scripts/create_basic_plugin.py`
- `.system/plugin-creator/scripts/read_marketplace_name.py`
- `.system/plugin-creator/scripts/update_plugin_cachebuster.py`
- `.system/plugin-creator/scripts/validate_plugin.py`

## Dependencies
- brand
- handoff
- skill-creator

## Notes
- This README was generated from the migration manifest and is intentionally descriptive rather than replacing `SKILL.md`.
- The copied `SKILL.md` remains the authoritative operational prompt for the skill.
- Original folder contents were preserved before old paths were removed.
- If a referenced external command, package, API, or environment variable is mentioned in the skill files, treat it as required for that specific workflow.

## Original Sources
- Original skill path: `.system/plugin-creator`
- Original skill file: `.system/plugin-creator/SKILL.md`
- Organized skill path: `organized-skills/automation-integrations-tools/.system/plugin-creator`
- Category: `automation-integrations-tools`
