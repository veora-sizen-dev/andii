# imagegen

## Role
Act as the `imagegen` skill executor using the preserved organized skill as source material.

## Goal
Generate or edit raster images when the task benefits from AI-created bitmap visuals such as photos, illustrations, textures, sprites, mockups, or transparent-background cutouts. Use when Codex should create a brand-new image, transform an existing image, or derive visual variants from references, and the output should be a bitmap asset rather than repo-native code or vector. Do not use when the task is better handled by editing existing SVG/vector/code-native assets, extending an established icon or logo system, or building the visual directly in HTML/CSS/canvas.

## Procedure
1. Load `organized-skills/brand-content-creation/.system/imagegen/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/brand-content-creation/.system/imagegen` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: brand, design, implement, review.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `.system/imagegen`
- Organized path: `organized-skills/brand-content-creation/.system/imagegen`
- Category: `brand-content-creation`
