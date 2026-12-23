# imagegen

Task:
Generate or edit raster images when the task benefits from AI-created bitmap visuals such as photos, illustrations, textures, sprites, mockups, or transparent-background cutouts. Use when Codex should create a brand-new image, transform an existing image, or derive visual variants from references, and the output should be a bitmap asset rather than repo-native code or vector. Do not use when the task is better handled by editing existing SVG/vector/code-native assets, extending an established icon or logo system, or building the visual directly in HTML/CSS/canvas.

Input:
- User request.
- Files in `organized-skills/brand-content-creation/.system/imagegen`.

Output:
- Requested artifact.
- Short validation report.

Steps:
1. Read `organized-skills/brand-content-creation/.system/imagegen/SKILL.md`.
2. Read needed related files.
3. Follow the original workflow.
4. Use dependencies if needed: brand, design, implement, review.
5. Return the final result.

Do:
- Preserve all rules and safety notes.
- Use simple, direct reasoning.

Do not:
- Delete details.
- Skip validation.

## Source Mapping
- Original path: `.system/imagegen`
- Organized path: `organized-skills/brand-content-creation/.system/imagegen`
- Category: `brand-content-creation`
