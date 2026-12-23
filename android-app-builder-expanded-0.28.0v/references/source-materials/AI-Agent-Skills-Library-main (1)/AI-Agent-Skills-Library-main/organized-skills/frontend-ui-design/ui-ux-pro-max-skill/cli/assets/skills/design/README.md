# design

## Purpose
Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini AI), corporate identity program (50 deliverables, CIP mockups), HTML presentations (Chart.js), banner design (22 styles, social/ads/web/print), icon design (15 styles, SVG, Gemini 3.1 Pro), social photos (HTML→screenshot, multi-platform). Actions: design logo, create CIP, generate mockups, build slides, design banner, generate icon, create social photos, social media images, brand identity, design system. Platforms: Facebook, Twitter, LinkedIn, YouTube, Instagram, Pinterest, TikTok, Threads, Google Ads.

## When to Use
Use this skill when a task matches the purpose above, when the original `SKILL.md` trigger language applies, or when an agent needs the preserved behavior from `ui-ux-pro-max-skill/cli/assets/skills/design`.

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
- `ui-ux-pro-max-skill/cli/assets/skills/design/SKILL.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/banner-sizes-and-styles.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/cip-deliverable-guide.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/cip-design.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/cip-prompt-engineering.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/cip-style-guide.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/design-routing.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/icon-design.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/logo-color-psychology.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/logo-design.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/logo-prompt-engineering.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/logo-style-guide.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/slides-copywriting-formulas.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/slides-create.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/slides-html-template.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/slides-layout-patterns.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/slides-strategies.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/slides.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/references/social-photos-design.md`
- `ui-ux-pro-max-skill/cli/assets/skills/design/scripts/cip/core.py`
- `ui-ux-pro-max-skill/cli/assets/skills/design/scripts/cip/generate.py`

## Dependencies
- brand
- design-system
- frontend-design
- implement
- review
- slides
- ui-styling
- ui-ux-pro-max

## Notes
- This README was generated from the migration manifest and is intentionally descriptive rather than replacing `SKILL.md`.
- The copied `SKILL.md` remains the authoritative operational prompt for the skill.
- Original folder contents were preserved before old paths were removed.
- If a referenced external command, package, API, or environment variable is mentioned in the skill files, treat it as required for that specific workflow.

## Original Sources
- Original skill path: `ui-ux-pro-max-skill/cli/assets/skills/design`
- Original skill file: `ui-ux-pro-max-skill/cli/assets/skills/design/SKILL.md`
- Organized skill path: `organized-skills/frontend-ui-design/ui-ux-pro-max-skill/cli/assets/skills/design`
- Category: `frontend-ui-design`
