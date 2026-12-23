# Curated additional repository skill audit

The user-supplied repository URLs were cloned at shallow depth and pinned by commit in `vendor/curated-additional-index.json`. Only the selected paths below were bundled. Full repositories were not bulk-injected. Each selected directory retains its own references, assets, and scripts where present. Static flags are review prompts, not proof of maliciousness; approval is still required before use.

| Group | Skill path | Status | Pinned commit | License evidence | Static flags |
|---|---|---|---|---|---|
| ui-ux-pro-max | `.claude/skills/ui-ux-pro-max` | PASS_WITH_REVIEW_FLAGS | `95b29e8302d4` | MIT | subprocess, os.environ, process.env, API_KEY, SECRET, npm install, eval(, fetch( |
| uxui-principles | `uxui-evaluator` | PASS_WITH_REVIEW_FLAGS | `87337a42ceb6` | UNVERIFIED; README says free to use/distribute | API_KEY |
| uxui-principles | `interface-auditor` | PASS_WITH_REVIEW_FLAGS | `87337a42ceb6` | UNVERIFIED; README says free to use/distribute | API_KEY |
| uxui-principles | `ai-interface-reviewer` | PASS_WITH_REVIEW_FLAGS | `87337a42ceb6` | UNVERIFIED; README says free to use/distribute | API_KEY |
| uxui-principles | `vibe-coding-advisor` | PASS_WITH_REVIEW_FLAGS | `87337a42ceb6` | UNVERIFIED; README says free to use/distribute | API_KEY |
| cuellar-design | `skills/design-systems` | PASS_WITH_REVIEW_FLAGS | `7e25e66e87f6` | MIT | npm install |
| cuellar-design | `skills/accessibility-audit` | PASS_WITH_REVIEW_FLAGS | `7e25e66e87f6` | MIT | npm install |
| cuellar-design | `skills/design-critique` | PASS_WITH_REVIEW_FLAGS | `7e25e66e87f6` | MIT | none observed |
| cuellar-design | `skills/ux-writing` | PASS_WITH_REVIEW_FLAGS | `7e25e66e87f6` | MIT | none observed |
| better-design | `skills/better-design` | PASS_WITH_REVIEW_FLAGS | `c373ad7fa122` | MIT | subprocess, process.env |
| emmraan-agent-skills | `skills/agent-meta/fullstack-guardian` | PASS_WITH_REVIEW_FLAGS | `4c2ea06aa2ab` | MIT | process.env, SECRET, fetch( |
| emmraan-agent-skills | `skills/devops-cloud/saas-production-engineering` | PASS_WITH_REVIEW_FLAGS | `4c2ea06aa2ab` | MIT | subprocess, SECRET |
| emmraan-agent-skills | `skills/devops-cloud/security-baseline` | PASS_WITH_REVIEW_FLAGS | `4c2ea06aa2ab` | MIT | SECRET |
| emmraan-agent-skills | `skills/databases-data/rag` | PASS_WITH_REVIEW_FLAGS | `4c2ea06aa2ab` | MIT | none observed |
| emmraan-agent-skills | `skills/backend-apis/nestjs` | PASS_WITH_REVIEW_FLAGS | `4c2ea06aa2ab` | MIT | none observed |
| emmraan-agent-skills | `skills/devops-cloud/github-actions-engineering` | PASS_WITH_REVIEW_FLAGS | `4c2ea06aa2ab` | MIT | SECRET, npm install |
| emmraan-agent-skills | `skills/databases-data/database-architecture` | PASS_WITH_REVIEW_FLAGS | `4c2ea06aa2ab` | MIT | none observed |

The UXUI Principles skills document an optional `UXUI_API_KEY`; no key is bundled or requested. The curated `.skill` archives are approval-gated and are not installed globally.

## Packaging normalization note

Before final packaging, the two Emmraan skills with unquoted colon-bearing descriptions (`github-actions-engineering` and `saas-production-engineering`) were normalized by quoting the YAML `description` value. The four `uxuiprinciples/agent-skills` selections had vendor metadata fields (`version`, `author`, `homepage`, `tags`, and optional `env`) moved under `metadata` to comply with the Agent Skills frontmatter allowlist. The optional `UXUI_API_KEY` declaration remains documentation only; no key is included.
