# imagegen

## Objective
Execute the `imagegen` skill while preserving the exact behavior and technical constraints from the organized source.

## Inputs
- User task or project context.
- Authoritative prompt: `organized-skills/brand-content-creation/.system/imagegen/SKILL.md`.
- Supporting files in `organized-skills/brand-content-creation/.system/imagegen`.

## Outputs
- The requested implementation, analysis, document, design, plan, review, or generated asset.
- Validation notes and failure handling details.

## Algorithm
1. Parse the user request and determine whether this skill applies.
2. Read `SKILL.md` and identify required inputs, tools, references, constraints, and expected outputs.
3. Inspect supporting files: `SKILL.md`, `cli.md`, `codex-network.md`, `image-api.md`, `prompting.md`, `sample-prompts.md`, `image_gen.py`, `remove_chroma_key.py`.
4. Apply dependency rules: brand, design, implement, review.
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
- Original path: `.system/imagegen`
- Organized path: `organized-skills/brand-content-creation/.system/imagegen`
- Category: `brand-content-creation`
