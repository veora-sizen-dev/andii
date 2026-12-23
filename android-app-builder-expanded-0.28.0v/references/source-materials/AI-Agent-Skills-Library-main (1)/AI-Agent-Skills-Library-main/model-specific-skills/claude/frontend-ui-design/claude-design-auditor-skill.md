# design-auditor

## Role
Act as the `design-auditor` skill executor using the preserved organized skill as source material.

## Goal
Audit designs against 19 rules across Figma files and code (HTML/CSS/React/Vue/Tailwind). Auto-detects framework and design system (MUI, Chakra, shadcn/ui, Ant Design, Radix, Bootstrap). Runs code superpowers across all 19 categories: aria, focus, contrast, tokens, responsive, motion, forms, navigation, spacing, states, microcopy, elevation, iconography/SVG. Flags color blindness risk. Audits dark patterns, ethical design, Nielsen's heuristics. Outputs before/after diffs, developer handoff reports, wireframe-to-spec. English and Korean. Triggers on: check my design, review my UI, audit my layout, is this accessible, design review, color contrast, WCAG, a11y, pixel perfect, Figma audit, CSS check, dark patterns, is this GDPR compliant, is this manipulative, is my form accessible, is my dark mode correct, wireframe to spec, heuristic review, Nielsen audit, usability heuristics, 디자인 검토, 접근성 확인, 색상 대비, 다크 패턴, 와이어프레임 스펙.

## Procedure
1. Load `organized-skills/frontend-ui-design/claude-design-auditor-skill/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/frontend-ui-design/claude-design-auditor-skill` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: brand, design, handoff, implement, review, teach.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `claude-design-auditor-skill`
- Organized path: `organized-skills/frontend-ui-design/claude-design-auditor-skill`
- Category: `frontend-ui-design`
