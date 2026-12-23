# openai-docs

Task:
Use when the user asks how to build with OpenAI products or APIs, asks about Codex itself or choosing Codex surfaces, needs up-to-date official documentation with citations, help choosing the latest model for a use case, or model upgrade and prompt-upgrade guidance; use OpenAI docs MCP tools for non-Codex docs questions, use the Codex manual helper first for broad Codex self-knowledge, and restrict fallback browsing to official OpenAI domains.

Input:
- User request.
- Files in `organized-skills/product-planning-issues/.system/openai-docs`.

Output:
- Requested artifact.
- Short validation report.

Steps:
1. Read `organized-skills/product-planning-issues/.system/openai-docs/SKILL.md`.
2. Read needed related files.
3. Follow the original workflow.
4. Use dependencies if needed: design, implement, review.
5. Return the final result.

Do:
- Preserve all rules and safety notes.
- Use simple, direct reasoning.

Do not:
- Delete details.
- Skip validation.

## Source Mapping
- Original path: `.system/openai-docs`
- Organized path: `organized-skills/product-planning-issues/.system/openai-docs`
- Category: `product-planning-issues`
