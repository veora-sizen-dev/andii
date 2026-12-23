# openai-docs

Use this skill to: Use when the user asks how to build with OpenAI products or APIs, asks about Codex itself or choosing Codex surfaces, needs up-to-date official documentation with citations, help choosing the latest model for a use case, or model upgrade and prompt-upgrade guidance; use OpenAI docs MCP tools for non-Codex docs questions, use the Codex manual helper first for broad Codex self-knowledge, and restrict fallback browsing to official OpenAI domains.

Inputs: user request, project context, and files under `organized-skills/product-planning-issues/.system/openai-docs`.
Outputs: the artifact requested by the skill and a concise validation summary.

Steps:
1. Read `organized-skills/product-planning-issues/.system/openai-docs/SKILL.md`.
2. Use important files: `SKILL.md`, `latest-model.md`, `prompting-guide.md`, `upgrade-guide.md`, `fetch-codex-manual.mjs`, `resolve-latest-model-info.js`.
3. Apply detected dependencies: design, implement, review.
4. Execute the preserved workflow and produce the requested output.

Rules:
- Keep all original constraints and edge cases.
- Do not summarize away technical details.
- Report assumptions and validation.

## Source Mapping
- Original path: `.system/openai-docs`
- Organized path: `organized-skills/product-planning-issues/.system/openai-docs`
- Category: `product-planning-issues`
