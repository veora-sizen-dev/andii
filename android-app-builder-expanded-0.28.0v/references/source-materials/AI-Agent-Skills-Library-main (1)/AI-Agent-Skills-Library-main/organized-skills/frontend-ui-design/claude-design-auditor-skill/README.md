# design-auditor

## Purpose
Audit designs against 19 rules across Figma files and code (HTML/CSS/React/Vue/Tailwind). Auto-detects framework and design system (MUI, Chakra, shadcn/ui, Ant Design, Radix, Bootstrap). Runs code superpowers across all 19 categories: aria, focus, contrast, tokens, responsive, motion, forms, navigation, spacing, states, microcopy, elevation, iconography/SVG. Flags color blindness risk. Audits dark patterns, ethical design, Nielsen's heuristics. Outputs before/after diffs, developer handoff reports, wireframe-to-spec. English and Korean. Triggers on: check my design, review my UI, audit my layout, is this accessible, design review, color contrast, WCAG, a11y, pixel perfect, Figma audit, CSS check, dark patterns, is this GDPR compliant, is this manipulative, is my form accessible, is my dark mode correct, wireframe to spec, heuristic review, Nielsen audit, usability heuristics, 디자인 검토, 접근성 확인, 색상 대비, 다크 패턴, 와이어프레임 스펙.

## When to Use
Use this skill when a task matches the purpose above, when the original `SKILL.md` trigger language applies, or when an agent needs the preserved behavior from `claude-design-auditor-skill`.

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
- `claude-design-auditor-skill/README.md`
- `claude-design-auditor-skill/SKILL.md`
- `claude-design-auditor-skill/references/animation.md`
- `claude-design-auditor-skill/references/color.md`
- `claude-design-auditor-skill/references/corner-radius.md`
- `claude-design-auditor-skill/references/elevation.md`
- `claude-design-auditor-skill/references/ethics.md`
- `claude-design-auditor-skill/references/figma-mcp.md`
- `claude-design-auditor-skill/references/heuristics.md`
- `claude-design-auditor-skill/references/i18n.md`
- `claude-design-auditor-skill/references/iconography.md`
- `claude-design-auditor-skill/references/microcopy.md`
- `claude-design-auditor-skill/references/navigation.md`
- `claude-design-auditor-skill/references/spacing.md`
- `claude-design-auditor-skill/references/states.md`
- `claude-design-auditor-skill/references/tokens.md`
- `claude-design-auditor-skill/references/typography.md`

## Dependencies
- brand
- design
- handoff
- implement
- review
- teach

## Notes
- This README was generated from the migration manifest and is intentionally descriptive rather than replacing `SKILL.md`.
- The copied `SKILL.md` remains the authoritative operational prompt for the skill.
- Original folder contents were preserved before old paths were removed.
- If a referenced external command, package, API, or environment variable is mentioned in the skill files, treat it as required for that specific workflow.

## Original Sources
- Original skill path: `claude-design-auditor-skill`
- Original skill file: `claude-design-auditor-skill/SKILL.md`
- Organized skill path: `organized-skills/frontend-ui-design/claude-design-auditor-skill`
- Category: `frontend-ui-design`
