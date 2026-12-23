# imagegen

Use this skill to: Generate or edit raster images when the task benefits from AI-created bitmap visuals such as photos, illustrations, textures, sprites, mockups, or transparent-background cutouts. Use when Codex should create a brand-new image, transform an existing image, or derive visual variants from references, and the output should be a bitmap asset rather than repo-native code or vector. Do not use when the task is better handled by editing existing SVG/vector/code-native assets, extending an established icon or logo system, or building the visual directly in HTML/CSS/canvas.

Inputs: user request, project context, and files under `organized-skills/brand-content-creation/.system/imagegen`.
Outputs: the artifact requested by the skill and a concise validation summary.

Steps:
1. Read `organized-skills/brand-content-creation/.system/imagegen/SKILL.md`.
2. Use important files: `SKILL.md`, `cli.md`, `codex-network.md`, `image-api.md`, `prompting.md`, `sample-prompts.md`, `image_gen.py`, `remove_chroma_key.py`.
3. Apply detected dependencies: brand, design, implement, review.
4. Execute the preserved workflow and produce the requested output.

Rules:
- Keep all original constraints and edge cases.
- Do not summarize away technical details.
- Report assumptions and validation.

## Source Mapping
- Original path: `.system/imagegen`
- Organized path: `organized-skills/brand-content-creation/.system/imagegen`
- Category: `brand-content-creation`
