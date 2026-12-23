# design

## Objective
Execute the `design` skill while preserving the exact behavior and technical constraints from the organized source.

## Inputs
- User task or project context.
- Authoritative prompt: `organized-skills/frontend-ui-design/ui-ux-pro-max-skill/cli/assets/skills/design/SKILL.md`.
- Supporting files in `organized-skills/frontend-ui-design/ui-ux-pro-max-skill/cli/assets/skills/design`.

## Outputs
- The requested implementation, analysis, document, design, plan, review, or generated asset.
- Validation notes and failure handling details.

## Algorithm
1. Parse the user request and determine whether this skill applies.
2. Read `SKILL.md` and identify required inputs, tools, references, constraints, and expected outputs.
3. Inspect supporting files: `SKILL.md`, `banner-sizes-and-styles.md`, `cip-deliverable-guide.md`, `cip-design.md`, `cip-prompt-engineering.md`, `cip-style-guide.md`, `design-routing.md`, `icon-design.md`, `logo-color-psychology.md`, `logo-design.md`.
4. Apply dependency rules: brand, design-system, frontend-design, implement, review, slides, ui-styling, ui-ux-pro-max.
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
- Original path: `ui-ux-pro-max-skill/cli/assets/skills/design`
- Organized path: `organized-skills/frontend-ui-design/ui-ux-pro-max-skill/cli/assets/skills/design`
- Category: `frontend-ui-design`
