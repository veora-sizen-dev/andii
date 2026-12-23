# design-system

## Purpose
Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales, component specs, strategic slide creation. Use for design tokens, systematic design, brand-compliant presentations.

## When to Use
Use this skill when a task matches the purpose above, when the original `SKILL.md` trigger language applies, or when an agent needs the preserved behavior from `design-system`.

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
- `design-system/SKILL.md`
- `design-system/data/slide-backgrounds.csv`
- `design-system/data/slide-charts.csv`
- `design-system/data/slide-color-logic.csv`
- `design-system/data/slide-copy.csv`
- `design-system/data/slide-layout-logic.csv`
- `design-system/data/slide-layouts.csv`
- `design-system/data/slide-strategies.csv`
- `design-system/data/slide-typography.csv`
- `design-system/references/component-specs.md`
- `design-system/references/component-tokens.md`
- `design-system/references/primitive-tokens.md`
- `design-system/references/semantic-tokens.md`
- `design-system/references/states-and-variants.md`
- `design-system/references/tailwind-integration.md`
- `design-system/references/token-architecture.md`
- `design-system/scripts/embed-tokens.cjs`
- `design-system/scripts/fetch-background.py`
- `design-system/scripts/generate-slide.py`
- `design-system/scripts/generate-tokens.cjs`
- `design-system/scripts/html-token-validator.py`

## Dependencies
- brand
- design
- handoff
- implement
- slides
- ui-styling

## Notes
- This README was generated from the migration manifest and is intentionally descriptive rather than replacing `SKILL.md`.
- The copied `SKILL.md` remains the authoritative operational prompt for the skill.
- Original folder contents were preserved before old paths were removed.
- If a referenced external command, package, API, or environment variable is mentioned in the skill files, treat it as required for that specific workflow.

## Original Sources
- Original skill path: `design-system`
- Original skill file: `design-system/SKILL.md`
- Organized skill path: `organized-skills/frontend-ui-design/design-system`
- Category: `frontend-ui-design`
