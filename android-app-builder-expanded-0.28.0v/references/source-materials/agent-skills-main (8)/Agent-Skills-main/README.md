<img width="2560" height="1440" alt="wookun-big-mech-002-copy" src="https://github.com/user-attachments/assets/08cfe3e4-76c0-4f56-ad26-d26c8c974da7" />

# AI Skills

**The production standard for reliable AI agent skills.**

[![Skills](https://img.shields.io/badge/115_Skills-0ea5e9?style=for-the-badge&logo=robot)](skills-count.json)
[![CI](https://img.shields.io/badge/CI-passing-brightgreen?style=for-the-badge&logo=github)](.github/workflows)
[![License](https://img.shields.io/badge/Apache_2.0-blue?style=for-the-badge)](LICENSE)
[![Spec](https://img.shields.io/badge/Follows_Agent_Skills_Spec-6366f1?style=for-the-badge)](https://agentskills.io/specification)
![Active](https://img.shields.io/badge/Maintained-active-success?style=for-the-badge)

> 115 complete, executable `SKILL.md` files that turn Claude Code, Codex, Gemini CLI, Cursor, and Copilot into consistently high-performing engineering agents.

**No stubs. No vague steps. No agent-specific hacks.** Every skill is written and validated to production standards. This is the reference collection serious teams rely on.

---

## Why This Repo Exists

Most agents today are held back by low-quality, inconsistent instructions.

This repository provides the missing standard: **115 production-grade, versioned skills** that agents can reliably load and execute.

Every skill here meets the bar teams expect from production software:
- Complete, concrete steps with full worked examples
- Edge cases, error handling, and explicit verification
- Strict automated validation on every change
- Designed to work across Claude Code, Codex, Gemini CLI, Cursor, and future agents

This is not another prompt library. It is the reference implementation for high-reliability agent behavior.

---

## Get Started in 30 Seconds

### Recommended (Agent CLI)

```bash
npx skills add your-org/ai-skills
```

### Manual

```bash
git clone https://github.com/your-org/ai-skills.git
```

Then point your agent at the `skills/` folder (see your agent's docs for loading external skill packs).

**See it work immediately:**

Tell your agent:

> "Use the `react-component-generator` skill to create a production-ready TypeScript data table component with sorting, pagination, and row selection."

A capable agent will load the full skill and produce a complete, typed component with Storybook stub, accessibility attributes, and verification steps — exactly as specified.

---

## Browse All 115 Skills

Skills live at `skills/<category>/<skill-name>/SKILL.md`.

### Quick Stats

| Category                  | # Skills | Primary Focus |
|---------------------------|----------|---------------|
| web-development           | 15       | Components, APIs, layouts, auth, performance, SEO, PWA, GraphQL, accessibility |
| devops                    | 12       | Docker, K8s, Terraform, CI/CD, Nginx, monitoring, backups, hardening, SSL, load balancing |
| data-analytics            | 10       | SQL, ETL/ELT, pandas, visualization, schemas, CSV/JSON, reporting, time series |
| ai-ml                     | 12       | Prompt engineering, RAG, embeddings, fine-tuning, agents, vector DBs, evaluation, benchmarking |
| security                  | 10       | Vulnerability scanning, API security, secrets, compliance, threat modeling, incident response, OWASP, JWT |
| content-writing           | 10       | READMEs, technical docs, API docs, changelogs, blogs, emails, press releases, user stories |
| code-quality              | 10       | Code review, refactoring, testing, coverage, dead code, profiling, architecture docs, linting, tech debt |
| mobile-development        | 8        | React Native, Flutter, auth, push notifications, offline storage, layouts, App Store, performance |
| project-management        | 8        | Sprint planning, tickets, retrospectives, roadmaps, stakeholder updates, risks, OKRs, meeting notes |
| business-finance          | 8        | Financial models, invoices, expense analysis, budgets, contracts, pitch decks, market analysis, ROI |
| productivity              | 8        | Workflow automation, email/calendar optimization, task prioritization, document summarization, notes, processes |
| research-analysis         | 4        | Literature reviews, competitive analysis, survey design, trend analysis |

**Complete index with one-sentence descriptions + direct links to every SKILL.md:**

→ **[docs/category-index.md](docs/category-index.md)** (recommended reading)

---

## Full Category Index (All 115 Skills)

<details open>
<summary><strong>🌐 web-development (15 skills)</strong></summary>

- [html-component-builder](skills/web-development/html-component-builder/SKILL.md) — Builds reusable, semantic HTML components from descriptions or wireframes.
- [css-animation-crafter](skills/web-development/css-animation-crafter/SKILL.md) — Creates CSS keyframe animations, transitions, and micro-interactions without JavaScript libraries.
- [react-component-generator](skills/web-development/react-component-generator/SKILL.md) — Generates production-ready React functional components with TypeScript, props interface, and JSDoc.
- [api-route-builder](skills/web-development/api-route-builder/SKILL.md) — Designs and implements RESTful or tRPC API routes with input validation, error handling, and OpenAPI documentation.
- [form-validator](skills/web-development/form-validator/SKILL.md) — Implements client-side and server-side form validation with accessible error messaging.
- [responsive-layout-system](skills/web-development/responsive-layout-system/SKILL.md) — Creates a responsive layout using CSS Grid and Flexbox with mobile-first breakpoints.
- [nextjs-app-scaffold](skills/web-development/nextjs-app-scaffold/SKILL.md) — Scaffolds a production Next.js 14+ App Router project with TypeScript, Tailwind, ESLint, Prettier, testing, and CI.
- [tailwind-design-system](skills/web-development/tailwind-design-system/SKILL.md) — Creates a Tailwind CSS design system with custom tokens, component classes, and dark mode.
- [websocket-integration](skills/web-development/websocket-integration/SKILL.md) — Integrates WebSocket real-time communication into a web application for chat, notifications, collaborative editing, or live dashboards.
- [auth-flow-builder](skills/web-development/auth-flow-builder/SKILL.md) — Implements authentication flows including login, registration, password reset, and session management using JWT, sessions, or OAuth.
- [seo-optimizer](skills/web-development/seo-optimizer/SKILL.md) — Implements technical SEO for web pages: meta tags, structured data, sitemap, robots.txt, and Core Web Vitals.
- [performance-auditor](skills/web-development/performance-auditor/SKILL.md) — Audits web application performance and generates an actionable improvement plan using Lighthouse and Web Vitals.
- [pwa-setup](skills/web-development/pwa-setup/SKILL.md) — Converts a web app to a Progressive Web App with offline support, install prompts, and push notifications.
- [graphql-schema-designer](skills/web-development/graphql-schema-designer/SKILL.md) — Designs GraphQL schemas with types, queries, mutations, subscriptions, and resolvers.
- [accessibility-auditor](skills/web-development/accessibility-auditor/SKILL.md) — Audits web interfaces for WCAG 2.1 AA compliance and generates a prioritized fix list.

</details>

<details>
<summary><strong>⚙️ devops (12 skills)</strong></summary>

- [docker-compose-generator](skills/devops/docker-compose-generator/SKILL.md) — Generates production-ready docker-compose.yml files for multi-service applications.
- [github-actions-pipeline](skills/devops/github-actions-pipeline/SKILL.md) — Creates GitHub Actions CI/CD pipelines with build, test, lint, and deploy stages.
- [kubernetes-deployment](skills/devops/kubernetes-deployment/SKILL.md) — Creates Kubernetes manifests for deploying containerized applications with scaling, health checks, and resource limits.
- [terraform-module-builder](skills/devops/terraform-module-builder/SKILL.md) — Creates reusable Terraform modules for cloud infrastructure.
- [nginx-config-generator](skills/devops/nginx-config-generator/SKILL.md) — Generates Nginx configurations for reverse proxying, load balancing, SSL termination, and static file serving.
- [ci-cd-optimizer](skills/devops/ci-cd-optimizer/SKILL.md) — Analyzes and optimizes CI/CD pipeline speed, reliability, and cost.
- [log-aggregator-setup](skills/devops/log-aggregator-setup/SKILL.md) — Sets up centralized log aggregation with structured logging, log levels, and alerting.
- [monitoring-dashboard](skills/devops/monitoring-dashboard/SKILL.md) — Creates monitoring dashboards and alerting rules for production services (Prometheus, Grafana, etc.).
- [backup-strategy](skills/devops/backup-strategy/SKILL.md) — Designs and implements a backup and disaster recovery strategy for databases and file storage.
- [security-hardening](skills/devops/security-hardening/SKILL.md) — Hardens server, container, and cloud infrastructure against common attacks.
- [ssl-certificate-manager](skills/devops/ssl-certificate-manager/SKILL.md) — Manages SSL/TLS certificates including provisioning, renewal, and multi-domain setup.
- [load-balancer-config](skills/devops/load-balancer-config/SKILL.md) — Configures load balancers for high availability, health checking, and traffic distribution.

</details>

<details>
<summary><strong>📊 data-analytics (10 skills)</strong></summary>

- [sql-query-optimizer](skills/data-analytics/sql-query-optimizer/SKILL.md) — Analyzes and optimizes slow SQL queries for PostgreSQL, MySQL, or SQLite.
- [data-pipeline-builder](skills/data-analytics/data-pipeline-builder/SKILL.md) — Designs and implements ETL/ELT data pipelines with error handling, retries, and monitoring.
- [pandas-data-cleaner](skills/data-analytics/pandas-data-cleaner/SKILL.md) — Cleans, transforms, and validates datasets using pandas.
- [visualization-generator](skills/data-analytics/visualization-generator/SKILL.md) — Creates data visualizations using matplotlib, seaborn, plotly, or D3.js.
- [database-schema-designer](skills/data-analytics/database-schema-designer/SKILL.md) — Designs normalized relational database schemas with proper constraints, indexes, and relationships.
- [csv-processor](skills/data-analytics/csv-processor/SKILL.md) — Parses, transforms, validates, and exports CSV files.
- [json-transformer](skills/data-analytics/json-transformer/SKILL.md) — Transforms, reshapes, and validates JSON data structures.
- [report-generator](skills/data-analytics/report-generator/SKILL.md) — Generates formatted data reports in PDF, Excel, or HTML from structured data.
- [time-series-analyzer](skills/data-analytics/time-series-analyzer/SKILL.md) — Analyzes time series data for trends, seasonality, anomalies, and forecasting.
- [etl-workflow-designer](skills/data-analytics/etl-workflow-designer/SKILL.md) — Designs a complete ETL workflow diagram and implementation plan for a given data movement scenario.

</details>

<details>
<summary><strong>🤖 ai-ml (12 skills)</strong></summary>

- [prompt-engineer](skills/ai-ml/prompt-engineer/SKILL.md) — Designs, tests, and iterates on LLM prompts for accuracy, reliability, and performance.
- [rag-pipeline-builder](skills/ai-ml/rag-pipeline-builder/SKILL.md) — Builds a Retrieval-Augmented Generation pipeline with document ingestion, chunking, embedding, vector search, and generation.
- [embeddings-builder](skills/ai-ml/embeddings-builder/SKILL.md) — Creates, stores, and queries text embeddings for semantic search, clustering, or similarity.
- [fine-tuning-preparer](skills/ai-ml/fine-tuning-preparer/SKILL.md) — Prepares datasets and training configurations for fine-tuning LLMs using LoRA, QLoRA, or SFT.
- [evaluation-harness](skills/ai-ml/evaluation-harness/SKILL.md) — Builds an evaluation harness to measure LLM accuracy, reliability, and performance on a task.
- [agent-chain-designer](skills/ai-ml/agent-chain-designer/SKILL.md) — Designs multi-step AI agent chains with tool use, planning, and error recovery.
- [vector-db-integrator](skills/ai-ml/vector-db-integrator/SKILL.md) — Integrates a vector database (Pinecone, Qdrant, Chroma, Weaviate, pgvector) into an application for semantic search or similarity queries.
- [synthetic-data-generator](skills/ai-ml/synthetic-data-generator/SKILL.md) — Generates synthetic training or test data using LLMs or statistical methods.
- [llm-router-builder](skills/ai-ml/llm-router-builder/SKILL.md) — Builds an LLM router that selects the right model or prompt based on task complexity, cost, or latency.
- [model-benchmarker](skills/ai-ml/model-benchmarker/SKILL.md) — Benchmarks LLM performance on speed, cost, accuracy, and token efficiency.
- [ml-model-trainer](skills/ai-ml/ml-model-trainer/SKILL.md) — Trains a traditional ML model (classification, regression, clustering) using scikit-learn or PyTorch.
- [api-wrapper-builder](skills/ai-ml/api-wrapper-builder/SKILL.md) — Creates a clean Python/TypeScript wrapper around an external AI API (OpenAI, Anthropic, Google AI, etc.).

</details>

<details>
<summary><strong>🔒 security (10 skills)</strong></summary>

- [vulnerability-scanner](skills/security/vulnerability-scanner/SKILL.md) — Runs automated vulnerability scans on codebases, dependencies, and containers.
- [api-security-auditor](skills/security/api-security-auditor/SKILL.md) — Audits REST or GraphQL APIs for OWASP API Top 10 vulnerabilities.
- [secret-detector](skills/security/secret-detector/SKILL.md) — Detects hardcoded secrets, API keys, and credentials in codebases and git history.
- [dependency-checker](skills/security/dependency-checker/SKILL.md) — Audits third-party dependencies for known vulnerabilities, license issues, and supply chain risks.
- [penetration-test-planner](skills/security/penetration-test-planner/SKILL.md) — Creates a structured penetration testing plan for web applications and APIs.
- [compliance-checker](skills/security/compliance-checker/SKILL.md) — Checks application and infrastructure compliance against SOC 2, GDPR, HIPAA, or PCI-DSS requirements.
- [threat-model-designer](skills/security/threat-model-designer/SKILL.md) — Creates a structured threat model for an application using STRIDE or PASTA methodology.
- [incident-responder](skills/security/incident-responder/SKILL.md) — Guides through the steps of a security incident response: detection, containment, eradication, and recovery.
- [jwt-security-auditor](skills/security/jwt-security-auditor/SKILL.md) — Audits JWT implementation for common security vulnerabilities.
- [owasp-checker](skills/security/owasp-checker/SKILL.md) — Reviews a web application against the OWASP Top 10 vulnerabilities.

</details>

<details>
<summary><strong>✍️ content-writing (10 skills)</strong></summary>

- [readme-builder](skills/content-writing/readme-builder/SKILL.md) — Creates comprehensive README.md files for software projects with badges, installation instructions, API docs, and examples.
- [technical-doc-generator](skills/content-writing/technical-doc-generator/SKILL.md) — Generates technical documentation including API references, architecture docs, runbooks, and architecture decision records.
- [api-doc-generator](skills/content-writing/api-doc-generator/SKILL.md) — Generates OpenAPI/Swagger documentation from code annotations or descriptions.
- [changelog-writer](skills/content-writing/changelog-writer/SKILL.md) — Writes structured changelogs following Keep a Changelog format from git logs or PR lists.
- [blog-post-writer](skills/content-writing/blog-post-writer/SKILL.md) — Writes technical blog posts and tutorials optimized for developer audiences.
- [email-campaign-writer](skills/content-writing/email-campaign-writer/SKILL.md) — Writes email campaign copy for onboarding sequences, announcements, newsletters, and re-engagement campaigns.
- [code-commenter](skills/content-writing/code-commenter/SKILL.md) — Adds JSDoc, docstrings, inline comments, and README sections to undocumented code.
- [press-release-writer](skills/content-writing/press-release-writer/SKILL.md) — Writes professional press releases for product launches, partnerships, funding rounds, and company news.
- [seo-content-optimizer](skills/content-writing/seo-content-optimizer/SKILL.md) — Optimizes existing content for SEO: keyword density, meta tags, headings, internal linking, and readability.
- [user-story-writer](skills/content-writing/user-story-writer/SKILL.md) — Writes well-structured user stories with acceptance criteria, edge cases, and definition of done.

</details>

<details>
<summary><strong>✅ code-quality (10 skills)</strong></summary>

- [code-reviewer](skills/code-quality/code-reviewer/SKILL.md) — Performs a comprehensive code review covering correctness, security, performance, maintainability, and style.
- [refactoring-planner](skills/code-quality/refactoring-planner/SKILL.md) — Analyzes code and creates a safe, incremental refactoring plan.
- [test-generator](skills/code-quality/test-generator/SKILL.md) — Generates unit tests, integration tests, and edge case tests for existing code.
- [coverage-analyzer](skills/code-quality/coverage-analyzer/SKILL.md) — Analyzes code test coverage, identifies untested paths, and prioritizes coverage improvements.
- [dead-code-detector](skills/code-quality/dead-code-detector/SKILL.md) — Detects and safely removes dead code, unused imports, and unreachable paths.
- [dependency-updater](skills/code-quality/dependency-updater/SKILL.md) — Safely updates outdated dependencies with changelog review, impact assessment, and testing.
- [performance-profiler](skills/code-quality/performance-profiler/SKILL.md) — Profiles application performance to identify CPU, memory, and I/O bottlenecks.
- [architecture-documenter](skills/code-quality/architecture-documenter/SKILL.md) — Documents software architecture using C4 model diagrams and ADRs.
- [linting-setup](skills/code-quality/linting-setup/SKILL.md) — Sets up linting, formatting, and pre-commit hooks for a project.
- [tech-debt-tracker](skills/code-quality/tech-debt-tracker/SKILL.md) — Identifies, categorizes, and creates a paydown plan for technical debt.

</details>

<details>
<summary><strong>📱 mobile-development (8 skills)</strong></summary>

- [react-native-component](skills/mobile-development/react-native-component/SKILL.md) — Builds React Native components with platform-specific styling, accessibility, and gesture handling.
- [flutter-widget-builder](skills/mobile-development/flutter-widget-builder/SKILL.md) — Creates Flutter widgets with proper state management, theming, and platform adaptations.
- [mobile-auth-flow](skills/mobile-development/mobile-auth-flow/SKILL.md) — Implements mobile authentication including biometrics, social login, and secure token storage.
- [push-notification-setup](skills/mobile-development/push-notification-setup/SKILL.md) — Sets up push notifications for iOS and Android using FCM and APNs.
- [offline-storage-handler](skills/mobile-development/offline-storage-handler/SKILL.md) — Implements offline-first data storage and sync for mobile apps.
- [mobile-layout-designer](skills/mobile-development/mobile-layout-designer/SKILL.md) — Designs mobile-first layouts with proper safe areas, notch handling, and dynamic type support.
- [app-store-submission](skills/mobile-development/app-store-submission/SKILL.md) — Prepares and submits an app to the Apple App Store or Google Play Store.
- [mobile-performance-optimizer](skills/mobile-development/mobile-performance-optimizer/SKILL.md) — Optimizes mobile app performance including render speed, startup time, and memory usage.

</details>

<details>
<summary><strong>📋 project-management (8 skills)</strong></summary>

- [sprint-planner](skills/project-management/sprint-planner/SKILL.md) — Plans and structures sprints with capacity estimation, task breakdown, and dependency mapping.
- [ticket-writer](skills/project-management/ticket-writer/SKILL.md) — Writes clear, actionable tickets with acceptance criteria, estimates, and context.
- [retrospective-facilitator](skills/project-management/retrospective-facilitator/SKILL.md) — Facilitates effective retrospectives with structured formats and actionable outcomes.
- [roadmap-generator](skills/project-management/roadmap-generator/SKILL.md) — Generates product or project roadmaps with milestones, themes, and prioritization.
- [stakeholder-update-writer](skills/project-management/stakeholder-update-writer/SKILL.md) — Writes clear, concise stakeholder updates and status reports.
- [risk-assessor](skills/project-management/risk-assessor/SKILL.md) — Identifies, assesses, and creates mitigation plans for project risks.
- [okr-designer](skills/project-management/okr-designer/SKILL.md) — Designs Objectives and Key Results (OKRs) aligned with strategy and measurable outcomes.
- [meeting-note-synthesizer](skills/project-management/meeting-note-synthesizer/SKILL.md) — Synthesizes meeting notes into action items, decisions, and follow-ups.

</details>

<details>
<summary><strong>💰 business-finance (8 skills)</strong></summary>

- [financial-model-builder](skills/business-finance/financial-model-builder/SKILL.md) — Builds financial models including revenue projections, cash flow, and scenario analysis.
- [invoice-generator](skills/business-finance/invoice-generator/SKILL.md) — Generates professional invoices with line items, taxes, payment terms, and templates.
- [expense-analyzer](skills/business-finance/expense-analyzer/SKILL.md) — Analyzes expenses, categorizes spending, detects anomalies, and generates reports.
- [budget-planner](skills/business-finance/budget-planner/SKILL.md) — Creates detailed budgets with categories, forecasts, variance tracking, and approval workflows.
- [contract-drafter](skills/business-finance/contract-drafter/SKILL.md) — Drafts contracts, agreements, NDAs, and service agreements with standard clauses and customization.
- [pitch-deck-outliner](skills/business-finance/pitch-deck-outliner/SKILL.md) — Outlines compelling pitch decks for investors with key slides, narrative flow, and data.
- [market-analysis](skills/business-finance/market-analysis/SKILL.md) — Conducts market analysis including TAM/SAM/SOM, competitor research, and opportunity sizing.
- [roi-calculator](skills/business-finance/roi-calculator/SKILL.md) — Calculates return on investment (ROI), payback period, and NPV for projects and initiatives.

</details>

<details>
<summary><strong>⚡ productivity (8 skills)</strong></summary>

- [workflow-automator](skills/productivity/workflow-automator/SKILL.md) — Designs and implements workflow automations using tools like Zapier, Make, n8n, or custom scripts.
- [email-organizer](skills/productivity/email-organizer/SKILL.md) — Organizes email inboxes with filters, labels, folders, and automation rules.
- [calendar-optimizer](skills/productivity/calendar-optimizer/SKILL.md) — Optimizes calendars for deep work, meeting load balancing, and time blocking.
- [task-prioritizer](skills/productivity/task-prioritizer/SKILL.md) — Prioritizes tasks using frameworks like Eisenhower, MoSCoW, or value/effort matrices.
- [document-summarizer](skills/productivity/document-summarizer/SKILL.md) — Summarizes long documents, meeting transcripts, or research papers into actionable insights.
- [note-organizer](skills/productivity/note-organizer/SKILL.md) — Organizes notes across tools (Obsidian, Notion, Roam) with tagging, linking, and retrieval systems.
- [process-documenter](skills/productivity/process-documenter/SKILL.md) — Documents business and technical processes with flowcharts, SOPs, and runbooks.
- [meeting-scheduler](skills/productivity/meeting-scheduler/SKILL.md) — Schedules meetings efficiently with availability finding, agenda templates, and follow-up automation.

</details>

<details>
<summary><strong>🔬 research-analysis (4 skills)</strong></summary>

- [literature-reviewer](skills/research-analysis/literature-reviewer/SKILL.md) — Conducts systematic literature reviews with search strategies, screening, and synthesis.
- [competitive-analyzer](skills/research-analysis/competitive-analyzer/SKILL.md) — Performs competitive analysis including feature comparison, positioning, and SWOT.
- [survey-designer](skills/research-analysis/survey-designer/SKILL.md) — Designs effective surveys with question types, bias reduction, and analysis plans.
- [trend-analyzer](skills/research-analysis/trend-analyzer/SKILL.md) — Analyzes trends from data, news, social, and research sources with forecasting and implications.

</details>

---

## For Agent Users

### How Skills Work

Skills are **triggered automatically** by the `description` field in the frontmatter. The description is the activation keyword phrase.

Explicit invocation also works:
> "Use the `nextjs-app-scaffold` skill to start a new project."

### Supported Agents & Tools

- Claude Code (Anthropic)
- Codex CLI (OpenAI)
- Gemini CLI (Google)
- Cursor, Windsurf, and other modern AI coding environments
- GitHub Copilot (via workspace instructions)

### Best Practices for Using Skills

- Be specific in your prompt — the richer the trigger, the better the skill activation.
- Paste relevant context (existing code, design specs, requirements) when invoking a skill.
- Ask the agent to "follow the verification steps in the skill" after it completes the main work.

---

## For Skill Authors & Contributors

We have extremely high standards because these instructions run in real agents that touch real code and infrastructure.

**Before submitting anything**, read these documents in order:

1. [docs/authoring-guide.md](docs/authoring-guide.md) — How to write an excellent SKILL.md
2. [CONTRIBUTING.md](CONTRIBUTING.md) — Full contribution process, style guide, PR checklist, category guide
3. Run `python scripts/validate.py` locally (it must pass cleanly)

All new skills must:
- Match the exact folder name in frontmatter
- Contain all required sections with real content
- Be ≥50 lines (no stubs)
- Include concrete examples and verification
- Pass CI validation
- Be manually tested with at least one real agent

See the full [PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) for the checklist that must be completed.

---

## Repository Health & Tooling

- **Validation**: `python scripts/validate.py` (checks frontmatter, naming, required sections, minimum length, and updates `skills-count.json`)
- **CI**: GitHub Actions runs on every PR touching `skills/**` and on main (see `.github/workflows/validate-skills.yml`)
- **Release process**: Tags (`v*.*.*`) automatically generate release notes + `skills-index.json` artifact (`.github/workflows/publish-release.yml`)
- **Dynamic skill count**: `skills-count.json` is the source of truth and is updated by the validator

---

## Contributing

Contributions are welcome and highly valued.

- New skill ideas → open a "New skill request" issue
- Bugs in existing skills → open a bug report
- Pull requests → must follow the PR template and pass all checks

Please read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md) before contributing.

---

## License

Licensed under the **Apache License, Version 2.0**.

See [LICENSE](LICENSE) for the full text.

---

## What Makes This Different

| Aspect                    | Typical "Skills" Repos          | This Repository                          |
|---------------------------|---------------------------------|------------------------------------------|
| Content quality           | Stubs, vague steps, placeholders| Full production instructions + examples  |
| Validation                | None or manual                  | Automated on every PR + line count gate  |
| Cross-agent compatibility | Often agent-specific            | Deliberately format-agnostic             |
| Maintenance               | One-off                         | CI, releases, living index, active growth|
| Real-world readiness      | Hit-or-miss                     | Designed for teams shipping with agents  |

This is the quality bar that serious agent engineering teams are adopting.

---

## Contributing & Roadmap

We are actively expanding the collection. New high-quality skills are welcome.

- Read [CONTRIBUTING.md](CONTRIBUTING.md) + [docs/authoring-guide.md](docs/authoring-guide.md)
- All PRs must pass validation and be manually tested with a real agent
- See open issues for requested skills

**Star the repo** if you want your agents (and your team's agents) to operate at a consistently higher level. It also helps surface this as the de-facto standard.

---

**Maintained to production standards.**  
[Agent Skills Spec](https://agentskills.io/specification) • [Full Index](docs/category-index.md) • [Authoring Guide](docs/authoring-guide.md) • [Contributing](CONTRIBUTING.md) • [Security](SECURITY.md)

If these skills improve your agents' reliability and output quality, star the repository. It directly helps more teams adopt the same high bar.
