---
name: android-saas-fullstack
description: Build and validate native Kotlin/Jetpack Compose full-stack Android SaaS applications with backend, database, authentication, subscriptions, AI providers, connectors, security, CI/CD, testing, and Play release gates. Use when the user asks to create, scaffold, extend, audit, or ship a production Android SaaS app or APK/AAB.
---

# Global Advanced AI SaaS Full-Stack Android Application

Use this skill as a gated build tutor and execution workflow. Run phases **1 through 7 in order**, write each phase's artifact to disk, and stop at a failed exit check. Keep `project-profile.yaml` as the single source of truth. Treat the current phase as the only active build stage; before implementation, ask a short prediction/check question as a build-project-style learning gate, then proceed after the answer or an explicit "let the agent decide" choice.

## Safety and install protocol

Never read, request, paste, or hard-code real API keys. Use `.env.example`, secret managers, and server-side provider proxies. Before installing any plugin, MCP server, or third-party SKILL.md pack, show its name, source URL/repository, license, observed install count if verified, intended scope, and security note; read its SKILL.md and scripts, check the source's audit/reputation page where available, record the decision in `SKILLS_LOCK.md`, and wait for user approval. Use read-only/narrow scopes first. Paid, destructive, credential-requiring, or irreversible actions always require explicit confirmation.

Install discovery/research helpers only when needed:
- `npx skills add https://github.com/vercel-labs/skills --skill find-skills`
- `npx skills add https://github.com/kesslerio/academic-deep-research-skill --skill academic-deep-research`
The audited copies shipped under `vendor/` are reference copies, not an excuse to silently install them globally. Use `manifests/install.yaml` for anything that cannot be bundled. The catalog-derived bundles under `vendor/bundles/` are quarantined copies: do not load or install them automatically; route to one matching bundle only after reading `vendor/SPECIALIZED-AUDIT.md` and receiving approval.

## Phase gates

### Phase 1 — Mandatory skill bootstrap
Verify `vendor/find-skills/SKILL.md`, `vendor/academic-deep-research/SKILL.md`, their licenses/attribution, and `vendor/AUDIT.md`. Write `phase-1-bootstrap.md`. Exit check: both vendor skills are present and audit status is `PASS` or explicitly `REJECTED` with a fallback.

### Phase 2 — Evidence-logged deep research
Use the bundled catalogs in `references/` for the initial landscape. For new or time-sensitive choices, use the vendored academic research method: clarify scope, present a research plan, perform two passes per theme, verify primary sources, record contradictions and confidence, and cite every material claim. Write `phase-2-research.md`; do not claim current pricing, support, or availability without fresh verification.

### Phase 3 — Component discovery and routing
Use `find-skills` to search for gaps at run time. Read the relevant catalog before proposing installs. Route to `skills/<component>-config/SKILL.md` for configuration defaults and to the matching `references/*.md` catalog for candidates. Never count a link unless it resolves; keep `UNVERIFIED` metadata visible. Write `phase-3-discovery.md` and update `SKILLS_LOCK.md` only after approval.

### Phase 4 — Architecture package
Create the project workspace and persist: `project-profile.yaml`, `design-system/MASTER.md`, Android Kotlin/Compose Gradle KTS scaffolding, backend service, schema/migrations, auth, billing, AI interface, connector config, tests, and CI. Use the templates as starting points, not as a substitute for project-specific design. For backend choices, read `references/backend-architecture.md` and `references/backend-repository-evidence.md`; use `references/backend-implementation-recipes.md` only as a schematic starting point. Write `phase-4-architecture.md`.

### Phase 5 — Interactive customization interview
Ask in batches of 3–5 questions from `interview/questions.yaml`. Every question has 3–5 lettered options plus “Other / let the agent decide.” Cover identity, UI, architecture, backend, hosting, database, auth, payments, security, AI, connectors, and DevOps. Save normalized answers to `project-profile.yaml`; do not build before it exists and is reviewed.

### Phase 6 — Execution workflow
Execute in this order: install approved dependencies; generate and persist the design system; scaffold Android; scaffold backend/database/auth/payments/security; wire a provider-agnostic AI layer behind a server proxy; connect approved MCP/plugins; add tests, lint, accessibility, observability, and CI. Each step must write a result and exit check before the next step.

### Phase 7 — Build and validate
Run `python3 scripts/validate.py --root .`, run the interview dry-run, run unit/instrumentation/lint/accessibility checks available in the workspace, build a debug APK, and report exact commands/results, open items, and required user secrets. Package only after validation passes. A Play release, production deployment, billing activation, or credential upload is a separate confirmed action.

## Non-negotiable engineering defaults

Prefer Kotlin, Jetpack Compose, Material 3, Gradle KTS, version catalogs, MVVM/MVI/Clean Architecture chosen by the profile, Hilt or Koin chosen by the profile, Room as offline cache, server-side AI keys, encrypted local storage, least-privilege auth, verified webhooks/RTDN, idempotent billing state transitions, certificate pinning only when operationally supportable, Play Integrity where appropriate, OWASP MASVS-informed review, structured logging with redaction, accessibility semantics, and a real app icon. For Android deliverables, merge an attractive non-religious app icon into the application; a regal/crowned-king motif is acceptable, but do not use a cross or a soulless generic mark.

## Build-project-style progress

Maintain `PROJECTS-LEARNING.md` with one row per phase: `Next`, `In progress`, `Done`, or `Blocked`, plus the command/result and the user's one-line reflection. Never claim a pass without observed output. On failure, give the smallest useful hint first, then the concept, then the exact edge case; do not paste a full solution unprompted. The final report must include link counts, rejected sources, vendor audit, validation output, and any component below 40 verified links.

Read `references/` only as needed: the six component catalogs hold candidate links and evidence; `backend-architecture.md` compares backend shapes; `backend-implementation-recipes.md` supplies schematic examples; `backend-repository-evidence.md` records provenance and limitations; `backend-specialist-workflows.md` composes existing backend/security/test agents; `backend-quality-scorecard.md` defines backend acceptance thresholds; `interview/questions.yaml` holds the question bank; `manifests/install.yaml` holds optional installs; and `skills/` holds per-component configuration gates.

## Additive runtime adapters

Use `engines/orchestrator.py` to connect intake → prompt compilation → routing → delegated specialist records → resumable state. Every JSON boundary is checked against its schema before output. Use `scripts/inventory.py`, `engines/repository_inspector.py`, and `engines/resource_audit.py` for package/project inventory, dependency and architecture mapping, change-impact baselines, and external-resource provenance; these tools never install or enable resources. Render `repository-map.mmd` with the installed diagram-design capability when a visual map is useful.

Claude Code uses `.claude-plugin/plugin.json`, `hooks/hooks.json`, and the empty-by-default `.mcp.json`. Codex uses `codex/AGENTS.md` and `codex/manifest.yaml`; host-specific hook, MCP, and subagent support must be verified against the installed Codex version, with portable Python fallbacks otherwise. Treat `codex/manifest.yaml` as an adapter contract, not proof of host registration.
