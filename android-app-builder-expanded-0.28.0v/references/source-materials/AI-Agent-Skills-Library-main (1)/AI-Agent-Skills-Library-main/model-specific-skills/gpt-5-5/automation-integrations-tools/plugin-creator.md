# plugin-creator

Use this skill to: Create and scaffold plugin directories for Codex with a required `.codex-plugin/plugin.json`, optional plugin folders/files, valid manifest defaults, and personal-marketplace entries by default. Use when Codex needs to create a new personal plugin, add optional plugin structure, generate or update marketplace entries for plugin ordering and availability metadata, or update an existing local plugin during development with the CLI-driven cachebuster and reinstall flow.

Inputs: user request, project context, and files under `organized-skills/automation-integrations-tools/.system/plugin-creator`.
Outputs: the artifact requested by the skill and a concise validation summary.

Steps:
1. Read `organized-skills/automation-integrations-tools/.system/plugin-creator/SKILL.md`.
2. Use important files: `SKILL.md`, `installing-and-updating.md`, `plugin-json-spec.md`, `create_basic_plugin.py`, `read_marketplace_name.py`, `update_plugin_cachebuster.py`, `validate_plugin.py`.
3. Apply detected dependencies: brand, handoff, skill-creator.
4. Execute the preserved workflow and produce the requested output.

Rules:
- Keep all original constraints and edge cases.
- Do not summarize away technical details.
- Report assumptions and validation.

## Source Mapping
- Original path: `.system/plugin-creator`
- Organized path: `organized-skills/automation-integrations-tools/.system/plugin-creator`
- Category: `automation-integrations-tools`
