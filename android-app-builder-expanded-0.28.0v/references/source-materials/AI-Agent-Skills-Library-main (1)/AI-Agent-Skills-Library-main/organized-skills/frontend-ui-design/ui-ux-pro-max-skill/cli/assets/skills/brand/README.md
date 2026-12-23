# brand

## Purpose
Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing assets, brand compliance, style guides.

## When to Use
Use this skill when a task matches the purpose above, when the original `SKILL.md` trigger language applies, or when an agent needs the preserved behavior from `ui-ux-pro-max-skill/cli/assets/skills/brand`.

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
- `ui-ux-pro-max-skill/cli/assets/skills/brand/SKILL.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/approval-checklist.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/asset-organization.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/brand-guideline-template.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/color-palette-management.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/consistency-checklist.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/logo-usage-rules.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/messaging-framework.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/typography-specifications.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/update.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/visual-identity.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/references/voice-framework.md`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/scripts/extract-colors.cjs`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/scripts/inject-brand-context.cjs`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/scripts/sync-brand-to-tokens.cjs`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/scripts/validate-asset.cjs`
- `ui-ux-pro-max-skill/cli/assets/skills/brand/templates/brand-guidelines-starter.md`

## Dependencies
- design
- review

## Notes
- This README was generated from the migration manifest and is intentionally descriptive rather than replacing `SKILL.md`.
- The copied `SKILL.md` remains the authoritative operational prompt for the skill.
- Original folder contents were preserved before old paths were removed.
- If a referenced external command, package, API, or environment variable is mentioned in the skill files, treat it as required for that specific workflow.

## Original Sources
- Original skill path: `ui-ux-pro-max-skill/cli/assets/skills/brand`
- Original skill file: `ui-ux-pro-max-skill/cli/assets/skills/brand/SKILL.md`
- Organized skill path: `organized-skills/frontend-ui-design/ui-ux-pro-max-skill/cli/assets/skills/brand`
- Category: `frontend-ui-design`
