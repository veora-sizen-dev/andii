# Contributing to AI Skills

Thank you for your interest in contributing to the AI Skills repository! This project aims to create the highest-quality, production-ready collection of reusable skills for AI coding agents.

Every contribution must meet the same production-grade standards as the initial 115 skills.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Create a New Skill](#how-to-create-a-new-skill)
- [Skill Folder Structure](#skill-folder-structure)
- [SKILL.md Template & Requirements](#skillmd-template--requirements)
- [Validation](#validation)
- [Pull Request Process](#pull-request-process)
- [Category Guide](#category-guide)
- [Style Guide](#style-guide)

## Code of Conduct

This project follows the [Contributor Covenant v2.1](CODE_OF_CONDUCT.md). By participating, you agree to uphold it.

## How to Create a New Skill

1. **Choose a category** (see [Category Guide](#category-guide) below).
2. **Create the folder**: `skills/<category>/<skill-name>/`
   - `skill-name` must be lowercase, use hyphens only, no leading/trailing/consecutive hyphens.
   - Must be descriptive and unique.
3. **Create `SKILL.md`** inside the folder with complete content (see template).
4. **Add supporting files** (optional but recommended for complex skills):
   - `scripts/` — helper scripts the skill references
   - `references/` — detailed docs, templates, examples
5. **Validate locally**: `python scripts/validate.py`
6. **Test with an agent**: Use Claude Code, Codex, Gemini CLI, or compatible agent to execute the skill instructions end-to-end.
7. **Submit a PR**.

## Skill Folder Structure

```
skills/<category>/<skill-name>/
├── SKILL.md                 # REQUIRED - The complete skill definition
├── scripts/                 # Optional - executable helpers referenced by the skill
│   └── example-script.py
├── references/              # Optional - detailed reference material
│   └── architecture.md
│   └── templates/
└── examples/                # Optional - additional example inputs/outputs
    └── input.json
```

## SKILL.md Template & Requirements

Every `SKILL.md` **must** follow this exact structure and pass `validate.py`.

```markdown
---
name: skill-name                    # REQUIRED. Must exactly match folder name
description: One-paragraph trigger  # REQUIRED. 1-1024 chars. WHAT + WHEN
license: Apache-2.0
compatibility: Claude Code, Codex, Gemini CLI
metadata:
  author: your-org-or-name
  version: "1.0"
  category: web-development
  tags: react, components, frontend
---

## Overview
[1-2 sentence human-readable summary]

## When to Use This Skill
- Bullet list of **specific** trigger conditions

## Prerequisites
- What must exist before the skill can be used (tools, env vars, auth, file structure)

## Steps
1. Concrete, numbered, copy-pasteable instruction
2. ...

## Examples
**Example 1: Description**
Input:
```
...
```
Expected output:
```
...
```

## Edge Cases & Error Handling
- What can go wrong
- How to detect and recover

## Verification
- How to confirm the skill completed successfully (specific commands or checks)

## References
- Links or relative paths to `references/` files if any
```

**Non-negotiable rules**:
- `name` MUST match the parent folder name exactly.
- Frontmatter must be valid YAML.
- All 7 body sections must be present.
- Minimum **50 lines** total (no stubs — production quality only).
- Steps must be **imperative, concrete, actionable** (e.g. "Run `npm install zod`" not "Install a validation library").
- Include at least **one full worked example** with realistic input → output.
- No hardcoded secrets or real credentials in examples.

See `docs/authoring-guide.md` for detailed writing tips.

## Validation

Run the validator locally before every PR:

```bash
python scripts/validate.py
```

It checks:
- Frontmatter validity and required fields
- `name` matches folder + naming rules (lowercase-hyphens)
- Description length
- All required sections present
- Minimum line count (no stubs)
- Total skill count (>=100 in CI)

CI will also run on every PR touching `skills/**`.

## Pull Request Process

1. Fork the repo and create a feature branch: `git checkout -b feat/add-my-skill`
2. Add your skill folder + files.
3. Run `python scripts/validate.py` locally and fix any errors.
4. Manually test the skill with at least one supported agent.
5. Update `docs/category-index.md` if adding to a new category or significantly changing counts (maintainers will help if needed).
6. Fill out the PR template completely.
7. Submit the PR.

**PR will be rejected if**:
- Any SKILL.md is a stub (<50 lines or missing sections)
- Validation fails
- Steps are vague ("do the thing")
- No concrete examples
- Hardcoded secrets present
- Name/folder mismatch

## Category Guide

Choose the most specific fitting category:

| Category            | Description                                      | Example Skills                     |
|---------------------|--------------------------------------------------|------------------------------------|
| web-development    | Frontend, backend web, frameworks, APIs, UI     | react-component-generator, pwa-setup |
| devops             | Infrastructure, CI/CD, containers, monitoring   | docker-compose-generator, terraform-module-builder |
| data-analytics     | Data processing, pipelines, visualization, DBs  | sql-query-optimizer, pandas-data-cleaner |
| ai-ml              | LLMs, agents, RAG, embeddings, training         | prompt-engineer, rag-pipeline-builder |
| security           | Auditing, hardening, compliance, secrets        | vulnerability-scanner, jwt-security-auditor |
| content-writing    | Docs, blogs, emails, changelogs, stories        | readme-builder, blog-post-writer |
| code-quality       | Reviews, refactoring, testing, linting          | code-reviewer, test-generator |
| mobile-development | iOS/Android, React Native, Flutter, stores      | react-native-component, app-store-submission |
| project-management | Planning, tracking, retros, OKRs, meetings      | sprint-planner, retrospective-facilitator |
| business-finance   | Models, invoices, budgets, contracts, ROI       | financial-model-builder, roi-calculator |
| productivity       | Automation, email, calendar, notes, tasks       | workflow-automator, task-prioritizer |
| research-analysis  | Literature, competitive, surveys, trends        | literature-reviewer, trend-analyzer |

If your skill doesn't fit cleanly, open a `new_skill_request` issue first.

## Style Guide

- **Use imperative mood** in Steps: "Run `command`", "Create file X with content Y", "Execute the following..."
- **Be specific**: Include exact commands, file paths, config snippets, and expected output.
- **Concrete examples always**: At least one full "Input → Output" pair that a real agent can follow.
- **No vague language**: Never say "use a good library" — name it and show how.
- **Accessibility & security by default**: Mention ARIA, secure defaults, least privilege in relevant skills.
- **Cross-agent compatible**: Core instructions must work for Claude Code, Codex, Gemini CLI, etc. Avoid agent-specific syntax unless in a compatibility note.
- **Keep SKILL.md focused**: Under ~400-500 lines. Move long templates, full code samples, or deep reference material to `references/`.
- **License**: All content Apache 2.0.
- **Tone**: Professional, direct, helpful — like high-quality internal engineering documentation.

## Local Development

```bash
# Clone
git clone https://github.com/YOUR-ORG/ai-skills.git
cd ai-skills

# Validate everything
python scripts/validate.py

# Count skills
find skills -name "SKILL.md" | wc -l

# Check for stub files
find skills -name "SKILL.md" -exec awk 'END{if(NR<50) print FILENAME, "STUB:", NR, "lines"}' {} \;
```

Thank you for helping build the best AI agent skills collection!
