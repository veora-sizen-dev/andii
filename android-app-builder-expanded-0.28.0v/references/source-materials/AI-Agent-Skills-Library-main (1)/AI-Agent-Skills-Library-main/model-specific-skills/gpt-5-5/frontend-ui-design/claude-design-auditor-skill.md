# design-auditor

Use this skill to: Audit designs against 19 rules across Figma files and code (HTML/CSS/React/Vue/Tailwind). Auto-detects framework and design system (MUI, Chakra, shadcn/ui, Ant Design, Radix, Bootstrap). Runs code superpowers across all 19 categories: aria, focus, contrast, tokens, responsive, motion, forms, navigation, spacing, states, microcopy, elevation, iconography/SVG. Flags color blindness risk. Audits dark patterns, ethical design, Nielsen's heuristics. Outputs before/after diffs, developer handoff reports, wireframe-to-spec. English and Korean. Triggers on: check my design, review my UI, audit my layout, is this accessible, design review, color contrast, WCAG, a11y, pixel perfect, Figma audit, CSS check, dark patterns, is this GDPR compliant, is this manipulative, is my form accessible, is my dark mode correct, wireframe to spec, heuristic review, Nielsen audit, usability heuristics, 디자인 검토, 접근성 확인, 색상 대비, 다크 패턴, 와이어프레임 스펙.

Inputs: user request, project context, and files under `organized-skills/frontend-ui-design/claude-design-auditor-skill`.
Outputs: the artifact requested by the skill and a concise validation summary.

Steps:
1. Read `organized-skills/frontend-ui-design/claude-design-auditor-skill/SKILL.md`.
2. Use important files: `README.md`, `SKILL.md`, `animation.md`, `color.md`, `corner-radius.md`, `elevation.md`, `ethics.md`, `figma-mcp.md`, `heuristics.md`, `i18n.md`.
3. Apply detected dependencies: brand, design, handoff, implement, review, teach.
4. Execute the preserved workflow and produce the requested output.

Rules:
- Keep all original constraints and edge cases.
- Do not summarize away technical details.
- Report assumptions and validation.

## Source Mapping
- Original path: `claude-design-auditor-skill`
- Organized path: `organized-skills/frontend-ui-design/claude-design-auditor-skill`
- Category: `frontend-ui-design`
