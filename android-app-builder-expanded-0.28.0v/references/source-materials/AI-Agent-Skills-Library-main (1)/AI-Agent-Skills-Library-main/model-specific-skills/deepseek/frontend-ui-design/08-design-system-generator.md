# design-system-generator

## Objective
Execute the `design-system-generator` skill while preserving the exact behavior and technical constraints from the organized source.

## Inputs
- User task or project context.
- Authoritative prompt: `organized-skills/frontend-ui-design/08-design-system-generator/SKILL.md`.
- Supporting files in `organized-skills/frontend-ui-design/08-design-system-generator`.

## Outputs
- The requested implementation, analysis, document, design, plan, review, or generated asset.
- Validation notes and failure handling details.

## Algorithm
1. Parse the user request and determine whether this skill applies.
2. Read `SKILL.md` and identify required inputs, tools, references, constraints, and expected outputs.
3. Inspect supporting files: `SKILL.md`.
4. Apply dependency rules: 03-web-design-guidelines, 05-website-rebuild, azerbaijan-website-build, brand, design, design-system, implement, local-business-rebuild, web-design-guidelines, website-rebuild.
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
- Original path: `08-design-system-generator`
- Organized path: `organized-skills/frontend-ui-design/08-design-system-generator`
- Category: `frontend-ui-design`
