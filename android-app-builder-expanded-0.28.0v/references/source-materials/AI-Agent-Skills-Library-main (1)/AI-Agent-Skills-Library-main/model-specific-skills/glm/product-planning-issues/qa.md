# qa

Task:
Interactive QA session where user reports bugs or issues conversationally, and the agent files GitHub issues. Explores the codebase in the background for context and domain language. Use when user wants to report bugs, do QA, file issues conversationally, or mentions "QA session".

Input:
- User request.
- Files in `organized-skills/product-planning-issues/mattpocock-skills/skills/deprecated/qa`.

Output:
- Requested artifact.
- Short validation report.

Steps:
1. Read `organized-skills/product-planning-issues/mattpocock-skills/skills/deprecated/qa/SKILL.md`.
2. Read needed related files.
3. Follow the original workflow.
4. Use dependencies if needed: implement, review.
5. Return the final result.

Do:
- Preserve all rules and safety notes.
- Use simple, direct reasoning.

Do not:
- Delete details.
- Skip validation.

## Source Mapping
- Original path: `mattpocock-skills/skills/deprecated/qa`
- Organized path: `organized-skills/product-planning-issues/mattpocock-skills/skills/deprecated/qa`
- Category: `product-planning-issues`
