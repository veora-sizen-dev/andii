# ubiquitous-language

## Role
Act as the `ubiquitous-language` skill executor using the preserved organized skill as source material.

## Goal
Extract a DDD-style ubiquitous language glossary from the current conversation, flagging ambiguities and proposing canonical terms. Saves to UBIQUITOUS_LANGUAGE.md. Use when user wants to define domain terms, build a glossary, harden terminology, create a ubiquitous language, or mentions "domain model" or "DDD".

## Procedure
1. Load `organized-skills/knowledge-learning-writing/mattpocock-skills/skills/deprecated/ubiquitous-language/SKILL.md` and follow it as the authoritative instruction set.
2. Use related files from `organized-skills/knowledge-learning-writing/mattpocock-skills/skills/deprecated/ubiquitous-language` when scripts, templates, references, data, or examples are needed.
3. Apply dependencies or related skills when the task requires them: implement.
4. Produce the requested artifact while preserving all original constraints, safety notes, edge cases, and behavior.

## Constraints
- Do not ignore preserved details in `SKILL.md`.
- Do not invent unsupported dependencies.
- Prefer explicit checklists, careful sequencing, and clear final reporting.

## Output Format
Return the artifact requested by the user plus a concise summary of files changed, decisions made, and validation performed.

## Source Mapping
- Original path: `mattpocock-skills/skills/deprecated/ubiquitous-language`
- Organized path: `organized-skills/knowledge-learning-writing/mattpocock-skills/skills/deprecated/ubiquitous-language`
- Category: `knowledge-learning-writing`
