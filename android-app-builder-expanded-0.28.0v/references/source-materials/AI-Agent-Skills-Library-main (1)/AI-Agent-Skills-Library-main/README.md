# LLM Agent Skills Library

> 📦 **124 production-ready AI agent skills** with model-specific variants for Claude, GPT, GLM, and DeepSeek.

Build better AI agents using reusable, documented, and model-optimized skills.

![Skills](https://img.shields.io/badge/skills-124-blue)
![Categories](https://img.shields.io/badge/categories-10-purple)
![Model%20Variants](https://img.shields.io/badge/model%20variants-620-green)
![Models](https://img.shields.io/badge/models-Claude%20%7C%20GPT%20%7C%20GLM%20%7C%20DeepSeek-orange)
![License](https://img.shields.io/badge/license-not%20specified-lightgrey)

![Repository overview](./assets/repository-overview.png)

This repository is **framework-agnostic**. The skills can be used with Claude Code, OpenAI Codex, Cline, Cursor, Roo Code, Continue, OpenHands, or custom AI agent systems.

---

## ✨ Features

- 📦 **124 organized agent skills**
- 🗂️ **10 practical categories**
- 🤖 **620 model-specific variants** across 5 model families
- 📖 `README.md` + `SKILL.md` for every canonical skill
- 🧾 Manifest and migration map included
- 🔌 Framework-agnostic: copy, adapt, or integrate anywhere

---

## 🚀 Quick Start

1. Browse [`organized-skills/`](./organized-skills/).
2. Choose a category.
3. Open a skill folder.
4. Read `README.md` for the human-friendly explanation.
5. Use `SKILL.md` as the actual agent instruction.

```text
organized-skills/
    ↓
engineering-workflows/
    ↓
your-skill/
    ├── README.md   # explains the skill
    └── SKILL.md    # use this in your agent
```

If you already know your target model, start from [`model-specific-skills/`](./model-specific-skills/) instead.

---

## 📂 Repository Structure

```text
.
├── organized-skills/          # Canonical source of truth
│   ├── SKILLS.md              # Human-readable skill index
│   ├── skills-manifest.json   # Machine-readable manifest
│   ├── MIGRATION_MAP.md       # Old path → new path mapping
│   └── <10 category folders>/
│
├── model-specific-skills/     # Model-adapted skill versions
│   ├── claude/
│   ├── gpt-5-5/
│   ├── gpt-5-4-and-earlier/
│   ├── glm/
│   └── deepseek/
│
├── SKILLS_OVERVIEW.md         # Full detailed overview
└── FINAL_CLEANUP_REPORT.json  # Cleanup verification summary
```

---

## 🗂️ Skill Categories

| Category | Skills | What it covers |
|---|---:|---|
| [`frontend-ui-design`](./organized-skills/frontend-ui-design/) | 24 | UI design, styling, design systems, themes, accessibility, visual audits |
| [`responsive-mobile-navigation`](./organized-skills/responsive-mobile-navigation/) | 12 | Mobile menus, drawers, touch behavior, viewport safety, responsive UI |
| [`website-business-builds`](./organized-skills/website-business-builds/) | 6 | Website rebuilds, business sites, localized pages, static galleries |
| [`brand-content-creation`](./organized-skills/brand-content-creation/) | 12 | Brand identity, banners, slides, articles, copy polish, content workflows |
| [`engineering-workflows`](./organized-skills/engineering-workflows/) | 15 | Implementation, architecture, domain modeling, prototypes, handoffs |
| [`code-quality-testing`](./organized-skills/code-quality-testing/) | 16 | Debugging, tests, reviews, refactors, merge conflicts, git guardrails |
| [`product-planning-issues`](./organized-skills/product-planning-issues/) | 10 | PRDs, issues, triage, QA, decision maps, planning workflows |
| [`knowledge-learning-writing`](./organized-skills/knowledge-learning-writing/) | 13 | Teaching, notes, writing, glossary, learning and knowledge workflows |
| [`automation-integrations-tools`](./organized-skills/automation-integrations-tools/) | 3 | Setup helpers, integrations, plugin/tool workflows |
| [`skill-authoring-meta`](./organized-skills/skill-authoring-meta/) | 13 | Writing, routing, maintaining, and improving skill systems |

---

## 🤖 Model-Specific Skill Sets

The canonical skills live in [`organized-skills/`](./organized-skills/). The same skills are also rewritten for different model styles:

| Model folder | Style |
|---|---|
| [`claude`](./model-specific-skills/claude/) | Structured, reasoning-friendly, clear constraints |
| [`gpt-5-5`](./model-specific-skills/gpt-5-5/) | Compact, direct, high-signal instructions |
| [`gpt-5-4-and-earlier`](./model-specific-skills/gpt-5-4-and-earlier/) | More explicit, step-by-step, lower ambiguity |
| [`glm`](./model-specific-skills/glm/) | Short, concrete, numbered, simple do/do-not rules |
| [`deepseek`](./model-specific-skills/deepseek/) | Detailed procedure, validation, failure handling |

Model-specific versions preserve the same skill behavior. Only the writing style and instruction structure are adapted.

---

## 🧪 Example

Want an agent to debug a hard bug?

```text
organized-skills/
    ↓
code-quality-testing/
    ↓
diagnosing-bugs/
    ├── README.md
    └── SKILL.md
```

Using Claude?

```text
model-specific-skills/
    ↓
claude/
    ↓
code-quality-testing/
    ↓
diagnosing-bugs.md
```

---

## 📚 Documentation

- [`SKILLS_OVERVIEW.md`](./SKILLS_OVERVIEW.md) — full detailed overview
- [`organized-skills/SKILLS.md`](./organized-skills/SKILLS.md) — complete skill index
- [`organized-skills/skills-manifest.json`](./organized-skills/skills-manifest.json) — machine-readable manifest
- [`organized-skills/MIGRATION_MAP.md`](./organized-skills/MIGRATION_MAP.md) — migration map
- [`organized-skills/migration-map.json`](./organized-skills/migration-map.json) — machine-readable migration map
- [`FINAL_CLEANUP_REPORT.json`](./FINAL_CLEANUP_REPORT.json) — cleanup summary

---

## 🔢 Counts

```text
Organized skills:            124
Categories:                  10
Model-specific sets:          5
Model-specific skill files: 620
Needs review after cleanup:   0
```

---

## 🧑‍🏫 New Here?

Think of this repository like a cookbook for AI agents:

- A **skill** is a recipe.
- A **category** is a cookbook chapter.
- A **model-specific version** is the same recipe rewritten for a different AI model.

Start with [`organized-skills/SKILLS.md`](./organized-skills/SKILLS.md), then open the category that matches your task.

---

## License

License not specified yet. Add a `LICENSE` file before public release if needed.
