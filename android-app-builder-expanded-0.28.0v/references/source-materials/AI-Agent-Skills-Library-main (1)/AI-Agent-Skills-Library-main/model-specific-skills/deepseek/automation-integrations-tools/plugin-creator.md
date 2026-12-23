# plugin-creator

## Objective
Execute the `plugin-creator` skill while preserving the exact behavior and technical constraints from the organized source.

## Inputs
- User task or project context.
- Authoritative prompt: `organized-skills/automation-integrations-tools/.system/plugin-creator/SKILL.md`.
- Supporting files in `organized-skills/automation-integrations-tools/.system/plugin-creator`.

## Outputs
- The requested implementation, analysis, document, design, plan, review, or generated asset.
- Validation notes and failure handling details.

## Algorithm
1. Parse the user request and determine whether this skill applies.
2. Read `SKILL.md` and identify required inputs, tools, references, constraints, and expected outputs.
3. Inspect supporting files: `SKILL.md`, `installing-and-updating.md`, `plugin-json-spec.md`, `create_basic_plugin.py`, `read_marketplace_name.py`, `update_plugin_cachebuster.py`, `validate_plugin.py`.
4. Apply dependency rules: brand, handoff, skill-creator.
5. Execute the workflow step by step.
6. Validate output against the original skill requirements.

## Validation
- Confirm required files and references exist.
- Confirm constraints and edge cases from `SKILL.md` were followed.
- Report any missing dependency or unsupported assumption.

## Failure Handling
- If a required tool or file is missing, stop and report exactly what is missing.
- If behavior is ambiguous, choose the safest interpretation and document it.

## Source Mapping
- Original path: `.system/plugin-creator`
- Organized path: `organized-skills/automation-integrations-tools/.system/plugin-creator`
- Category: `automation-integrations-tools`
