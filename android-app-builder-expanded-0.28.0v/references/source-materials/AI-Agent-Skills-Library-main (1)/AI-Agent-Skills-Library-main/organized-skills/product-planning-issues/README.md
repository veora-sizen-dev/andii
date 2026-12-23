# product-planning-issues

PRDs, issue creation, triage, QA sessions, decision mapping, refactor planning, and product/work planning flows.

## Included skills

- **openai-docs**
  - Original path: `.system/openai-docs`
  - New path: `organized-skills/product-planning-issues/.system/openai-docs`
  - Purpose: Use when the user asks how to build with OpenAI products or APIs, asks about Codex itself or choosing Codex surfaces, needs up-to-date official documentation with citations, help choosing the latest model for a use case, or model upgrade and prompt-upgrade guidance; use OpenAI docs MCP tools for non-Codex docs questions, use the Codex manual helper first for broad Codex self-knowledge, and restrict fallback browsing to official OpenAI domains.
  - Detected references/dependencies: design, implement, review
- **decision-mapping**
  - Original path: `decision-mapping`
  - New path: `organized-skills/product-planning-issues/decision-mapping`
  - Purpose: Turn a loose idea into a sequenced map of investigation tickets, then drive them to resolution one at a time.
  - Detected references/dependencies: design, domain-modeling, grilling, implement, prototype, to-prd
- **handoff**
  - Original path: `handoff`
  - New path: `organized-skills/product-planning-issues/handoff`
  - Purpose: Compact the current conversation into a handoff document for another agent to pick up.
- **loop-me**
  - Original path: `loop-me`
  - New path: `organized-skills/product-planning-issues/loop-me`
  - Purpose: Grill me about specs for the workflows I want to build, within this workspace.
  - Detected references/dependencies: design, grilling, implement, review
- **qa**
  - Original path: `mattpocock-skills/skills/deprecated/qa`
  - New path: `organized-skills/product-planning-issues/mattpocock-skills/skills/deprecated/qa`
  - Purpose: Interactive QA session where user reports bugs or issues conversationally, and the agent files GitHub issues. Explores the codebase in the background for context and domain language. Use when user wants to report bugs, do QA, file issues conversationally, or mentions "QA session".
  - Detected references/dependencies: implement, review
- **to-issues**
  - Original path: `mattpocock-skills/skills/engineering/to-issues`
  - New path: `organized-skills/product-planning-issues/mattpocock-skills/skills/engineering/to-issues`
  - Purpose: Break a plan, spec, or PRD into independently-grabbable issues on the project issue tracker using tracer-bullet vertical slices.
  - Detected references/dependencies: implement, prototype, setup-matt-pocock-skills, triage
- **to-prd**
  - Original path: `mattpocock-skills/skills/engineering/to-prd`
  - New path: `organized-skills/product-planning-issues/mattpocock-skills/skills/engineering/to-prd`
  - Purpose: Turn the current conversation into a PRD and publish it to the project issue tracker — no interview, just synthesis of what you've already discussed.
  - Detected references/dependencies: implement, prototype, setup-matt-pocock-skills, triage
- **triage**
  - Original path: `mattpocock-skills/skills/engineering/triage`
  - New path: `organized-skills/product-planning-issues/mattpocock-skills/skills/engineering/triage`
  - Purpose: Move issues and external PRs through a state machine of triage roles — categorise, verify, grill if needed, and write agent-ready briefs.
  - Detected references/dependencies: design, domain-modeling, grilling, implement, setup-matt-pocock-skills
- **decision-mapping**
  - Original path: `mattpocock-skills/skills/in-progress/decision-mapping`
  - New path: `organized-skills/product-planning-issues/mattpocock-skills/skills/in-progress/decision-mapping`
  - Purpose: Turn a loose idea into a sequenced map of investigation tickets, then drive them to resolution one at a time.
  - Detected references/dependencies: design, domain-modeling, grilling, implement, prototype, to-prd
- **qa**
  - Original path: `qa`
  - New path: `organized-skills/product-planning-issues/qa`
  - Purpose: Interactive QA session where user reports bugs or issues conversationally, and the agent files GitHub issues. Explores the codebase in the background for context and domain language. Use when user wants to report bugs, do QA, file issues conversationally, or mentions "QA session".
  - Detected references/dependencies: implement, review

## Original skill names if renamed or moved

No SKILL.md `name` values were intentionally changed. Skills were copied into this category while preserving original folder contents and filenames.

## Notes about preserved behavior

All original files, references, scripts, templates, and documentation inside each skill directory were copied without destructive summarization. Original source skill folders remain in place.
