# openai-docs

## Role
Act as the `openai-docs` skill executor using the preserved organized skill as source material.

## Goal
Use when the user asks how to build with OpenAI products or APIs, asks about Codex itself or choosing Codex surfaces, needs up-to-date official documentation with citations, help choosing the latest model for a use case, or model upgrade and prompt-upgrade guidance; use OpenAI docs MCP tools for non-Codex docs questions, use the Codex manual helper first for broad Codex self-knowledge, and restrict fallback browsing to official OpenAI domains.

## Procedure
1. Load `organized-skills/product-planning-issues/.system/openai-docs/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/product-planning-issues/.system/openai-docs` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: design, implement, review.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `.system/openai-docs`
- Organized path: `organized-skills/product-planning-issues/.system/openai-docs`
- Category: `product-planning-issues`
