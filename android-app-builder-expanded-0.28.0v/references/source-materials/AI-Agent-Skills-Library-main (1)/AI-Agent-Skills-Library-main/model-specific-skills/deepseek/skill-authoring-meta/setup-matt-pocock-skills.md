# setup-matt-pocock-skills

## Objective
Execute the `setup-matt-pocock-skills` skill while preserving the exact behavior and technical constraints from the organized source.

## Inputs
- User task or project context.
- Authoritative prompt: `organized-skills/skill-authoring-meta/mattpocock-skills/skills/engineering/setup-matt-pocock-skills/SKILL.md`.
- Supporting files in `organized-skills/skill-authoring-meta/mattpocock-skills/skills/engineering/setup-matt-pocock-skills`.

## Outputs
- The requested implementation, analysis, document, design, plan, review, or generated asset.
- Validation notes and failure handling details.

## Algorithm
1. Parse the user request and determine whether this skill applies.
2. Read `SKILL.md` and identify required inputs, tools, references, constraints, and expected outputs.
3. Inspect supporting files: `SKILL.md`.
4. Apply dependency rules: design, diagnosing-bugs, implement, improve-codebase-architecture, qa, tdd, to-issues, to-prd, triage.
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
- Original path: `mattpocock-skills/skills/engineering/setup-matt-pocock-skills`
- Organized path: `organized-skills/skill-authoring-meta/mattpocock-skills/skills/engineering/setup-matt-pocock-skills`
- Category: `skill-authoring-meta`
