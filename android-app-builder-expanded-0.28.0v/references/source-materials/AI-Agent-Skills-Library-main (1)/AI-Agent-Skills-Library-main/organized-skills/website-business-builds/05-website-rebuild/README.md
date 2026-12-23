# website-rebuild

## Purpose
Full website rebuild agent. Takes an existing website URL and rebuilds it from

## When to Use
Use this skill when a task matches the purpose above, when the original `SKILL.md` trigger language applies, or when an agent needs the preserved behavior from `05-website-rebuild`.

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
- `05-website-rebuild/SKILL.md`
- `05-website-rebuild/references/accessibility-spec.md`
- `05-website-rebuild/references/design-rules.md`
- `05-website-rebuild/references/nano-banana.md`
- `05-website-rebuild/references/phase-details.md`
- `05-website-rebuild/scripts/contrast-check.js`

## Dependencies
- brand
- design
- design-system
- design-system-generator
- frontend-design
- implement
- qa
- review
- web-design-guidelines

## Notes
- This README was generated from the migration manifest and is intentionally descriptive rather than replacing `SKILL.md`.
- The copied `SKILL.md` remains the authoritative operational prompt for the skill.
- Original folder contents were preserved before old paths were removed.
- If a referenced external command, package, API, or environment variable is mentioned in the skill files, treat it as required for that specific workflow.

## Original Sources
- Original skill path: `05-website-rebuild`
- Original skill file: `05-website-rebuild/SKILL.md`
- Organized skill path: `organized-skills/website-business-builds/05-website-rebuild`
- Category: `website-business-builds`
