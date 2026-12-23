# Specialized catalog skill audit

Source: `full_stack_android_ai_saas_agent_skills_catalog.md`. A URL resolving to a `SKILL.md` is discovery evidence, not a license or security approval. Each selected skill was fetched, checked for frontmatter (with unsupported `compatibility` keys normalized under `metadata.compatibility`), scanned for credential/network/shell-risk indicators, and packaged separately. Review flags require human approval before installation or execution.

| Skill | Source | Status | License evidence | Static review flags |
|---|---|---|---|---|
| `nestjs` | https://github.com/TerminalSkills/skills/blob/main/skills/nestjs/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | curl , process.env, SECRET |
| `fastapi` | https://github.com/TerminalSkills/skills/blob/main/skills/fastapi/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | os.environ, API_KEY, SECRET, pip install |
| `graphql` | https://github.com/TerminalSkills/skills/blob/main/skills/graphql/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | npm install |
| `openapi-spec` | https://github.com/TerminalSkills/skills/blob/main/skills/openapi-spec/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | process.env, npm install |
| `supabase` | https://github.com/TerminalSkills/skills/blob/main/skills/supabase/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | curl , process.env, API_KEY, SECRET, npm install |
| `github-actions` | https://github.com/TerminalSkills/skills/blob/main/skills/github-actions/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | SECRET, pip install |
| `terraform-iac` | https://github.com/TerminalSkills/skills/blob/main/skills/terraform-iac/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | SECRET |
| `stripe-billing` | https://github.com/TerminalSkills/skills/blob/main/skills/stripe-billing/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | process.env, SECRET, npm install |
| `security-audit` | https://github.com/TerminalSkills/skills/blob/main/skills/security-audit/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | os.environ, SECRET, npm install, pip install |
| `better-auth` | https://github.com/TerminalSkills/skills/blob/main/skills/better-auth/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | process.env, SECRET, npm install |
| `database-schema-designer` | https://github.com/TerminalSkills/skills/blob/main/skills/database-schema-designer/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |
| `rag-engineer` | https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/rag-engineer/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |
| `vector-database-engineer` | https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-engineering-platform/skills/vector-database-engineer/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |
| `postgres-best-practices` | https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-data-analytics/skills/postgres-best-practices/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |
| `api-security-best-practices` | https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-api-platform-builder/skills/api-security-best-practices/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | SECRET |
| `threat-modeling-expert` | https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-aas-security-engineer/skills/threat-modeling-expert/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |
| `observability-setup` | https://github.com/TerminalSkills/skills/blob/main/skills/observability-setup/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | npm install, pip install |
| `react-best-practices` | https://github.com/sickn33/agentic-awesome-skills/blob/main/plugins/aasb-web-app/skills/react-best-practices/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |
| `accessibility-auditor` | https://github.com/TerminalSkills/skills/blob/main/skills/accessibility-auditor/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |
| `frontend-design` | https://github.com/TerminalSkills/skills/blob/main/skills/frontend-design/SKILL.md | PASS_WITH_REVIEW_FLAGS | FOUND at main/LICENSE | none observed |

No selected skill was installed globally. The `.skill` files under `vendor/bundles/` are quarantined, approval-gated copies. Re-audit upstream content before use.
