---
name: android-app-builder-expanded
description: Build, inspect, modernize, and troubleshoot Android applications using the included Android development skill library. Use when a request concerns Android app architecture, Kotlin, Jetpack Compose, UI/UX, Android platform APIs, testing, publishing, Android TV, Wear OS, XR/glasses, or Android full-stack/mobile SaaS implementation.
---

# Android App Builder (Expanded)

> Package name (fixed by brief): `android-app-builder-expanded`. The former frontmatter name `android-app-builder` is retained only as a search alias in this note; the canonical skill name is `android-app-builder-expanded`.

Use this skill as a consolidated entry point to the Android application-development material bundled with it. The attached reference library is the authoritative technical content: prefer the most specific topic guide and its adjacent examples, scripts, and assets over generalized summaries. Do not imply that bundled guidance is current beyond what the source itself states; identify source/version context when available and flag compatibility uncertainty.

## Select the right material

1. Identify the user’s target: native Android, Compose/UI, architecture, quality/testing, Android TV, Wear OS, XR/glasses, or full-stack Android SaaS.
2. Search `references/source-materials/` for the closest `SKILL.md`, README, topic document, or reference file. Search filenames and relevant terms before reading broad collections.
3. Read the chosen topic skill and follow its links to references, examples, scripts, and assets. Resolve links relative to the containing file; the source hierarchy is retained beneath the collection directories.
4. When multiple sources overlap, prefer the directly scoped Android topic guidance; combine compatible advice and call out genuine source disagreement rather than silently choosing or repeating it.
5. Before suggesting commands or code changes, inspect relevant scripts/configuration and tailor paths to the user’s actual project. Explain prerequisites and avoid claiming a command/test succeeded unless it was run.

## Collection map

- `references/source-materials/`: expanded source documents, code examples, scripts, configs, test material, and assets. The top-level paths identify source collection/repository; upstream relative structure is retained as far as practical.
- `assets/source-archives/`: original uploaded archive and embedded `.zip`/`.skill` payloads preserved byte-for-byte for audit/recovery. Expanded contents are also available in the reference tree.
- `references/source-manifest.json`: inventory of retained expanded files and exact duplicate copies mapped to the retained file.

The library includes materials for Android app building and adjacent general development workflows because those were present in the supplied archive. Use only material relevant to the request; do not present unrelated bundled skills as Android-specific.

## Integrity and attribution

The source bundle contains multiple overlapping repositories and skill bundles. Exact byte-identical extracted files are stored once to avoid duplication, with alternate source paths recorded in the manifest. Files that differ remain separate, preserving their original collection context. Original archive payloads are retained unchanged. Do not invent missing source material or repair technical content by guessing; if a source link/path is broken, search the consolidated tree for the intended target and clearly state any unresolved reference.

## Frontend & UI/UX domain (native Android)

This pack adds an executable UI/UX engineering layer on top of the source library. Use it when the
request involves Compose screens, design systems, adaptive layouts, accessibility, RTL, or the
architecture around them. Start at `references/ui-ux/README.md` (index, version matrix, quickstart).

- **Patterns and checklists:** `references/ui-ux/01-architecture.md` … `16-limitations.md` — UDF
  contracts, screen generation, components, tokens, adaptive layouts, accessibility, localization,
  motion, performance, testing, modular Gradle, Navigation 3, repository evidence, specialist
  workflows, scorecard, limitations.
- **Tooling:** `scripts/ui_ux/generate_theme.py` (Material 3 palette + contrast report),
  `scaffold_screen.py` (feature module from templates), `a11y_static_audit.py` (static
  accessibility/RTL audit), `validate_pack.py` (pack integrity).
- **Reference implementation:** `assets/ui-ux/reference-app/` — the Threadline app (6 modules,
  MVI, Navigation 3, adaptive list-detail, Arabic RTL, 42 JVM tests, 7 verified screenshots).
- **Templates:** `assets/ui-ux/templates/feature-module/` and `assets/ui-ux/templates/convention-plugins/`.
- **Specialist agents:** `assets/ui-ux/agents/` — architect, design system, adaptive layout,
  accessibility auditor, Compose test engineer; sequencing in
  `references/ui-ux/14-specialist-workflows.md`.
- **Evaluation suite:** `evals/ui-ux/cases.json` (10 behavioral cases with machine-checkable
  assertions).
- **Validation and change history:** `VALIDATION-REPORT.md`, `EVOLUTION.md`, `CHANGELOG.md`, `change-manifest.json`.

Ground rules: prefer native Compose over WebView; keep existing library material authoritative
where it applies; run the gates in `references/ui-ux/10-testing.md` before claiming a screen works.

## Backend Engineering domain (SaaS APIs, identity, tenancy)

This pack adds the service-side layer for Android SaaS products: REST/GraphQL contracts, OAuth2/OIDC,
RBAC/ABAC, tenant isolation, realtime/events, serverless functions, storage, rate limits, resilience,
versioning, scaling and secure deployment. Start at `references/backend/README.md` for the index,
decision tree and version matrix.

- **Architecture and decisions:** `references/backend/01-service-architecture.md` …
  `18-limitations.md` — modular monolith vs services, BaaS selection, API design, identity,
  authorization, multi-tenancy, realtime, functions, storage, rate limits, versioning, deployment,
  security testing, observability, data/migrations, specialist workflows, scorecard and limits.
- **Blueprints:** `references/backend/blueprints/` — BaaS-first, modular monolith, identity
  federation, event-driven, plus a composition matrix that explains when *not* to combine
  Appwrite, Supabase, NestJS and Keycloak.
- **Repository intelligence:** `references/backend/repositories/` — Appwrite, Supabase, NestJS and
  Keycloak inspected at pinned commits; each report records inspected components, extracted
  patterns, actual use, receiving modules, evidence paths and license/compatibility notes.
- **Executable references:** `assets/backend/reference-service/` (NestJS 12.6.3 ESM: strict JWKS,
  tenant guard, default-deny policy, idempotency, outbox, rate limits, RFC 9457 errors, OpenAPI),
  `assets/backend/reference-sql/` (PostgreSQL RLS with membership/ownership policies), and
  `assets/backend/keycloak/` (idempotent realm setup, sanitized export, runtime conformance checks).
- **Tooling:** `scripts/backend/inspect_repository.py`, `selection_advisor.py`, `policy_lint.py`,
  `openapi_lint.py`, `jwt_conformance.py`, `scaffold_backend_feature.py`,
  `verify_repository_evidence.py`, `validate_backend_pack.py`.
- **Templates and agents:** `assets/backend/templates/feature-module/` for the feature scaffolder;
  `assets/backend/agents/` for architect, identity/security, tenancy/data, API/realtime and
  SRE/reliability briefs.
- **Evaluation suite:** `evals/backend/cases.json` (12 behavioral cases with machine-checkable
  assertions) and `tests/backend/` (12 Python tooling tests).
- **Validation and change history:** `BACKEND-VALIDATION-REPORT.md`,
  `references/backend/evidence/`, `EVOLUTION.md` cycle 003, `CHANGELOG.md` 0.3.0,
  `change-manifest-cycle-003.json`.

Ground rules: the verified token is the authority for identity and tenant; headers are routing
hints. Scope every data access in code and, where supported, in the database. Every retryable write
needs an idempotency contract and every event a stable ID. Do not combine two BaaS platforms or two
identity providers without a concrete, documented reason. Prefer the modular monolith until a
measured boundary forces a split. Run the negative tests before claiming a backend is secure.

## Durable NestJS modular-monolith productionization (0.15.0)

For the existing NestJS reference's productionization path, start at
`references/backend/nestjs-production/README.md`. It adds Flyway-style PostgreSQL migrations for
tenant-scoped idempotency, job control and outbox; transaction-local RLS/pool rules; a leased,
fenced outbox relay; backup/restore and disposable-DB test procedures; and an ADR selecting one
BullMQ backend instead of Temporal. This layer is an implementation scaffold and test contract,
not a production service: the original in-memory reference stays unchanged and explicitly
non-production. See `SOURCE-EVIDENCE.md` for versions/licenses and tool-access limitations.

## Agent Intelligence domain (optional server-side agent workflows)

Use this domain only when the Android product needs a backend agent capability—not to run Python
frameworks or provider credentials in an APK. Start at `references/agent-intelligence/README.md` and
`registry.json`; run `scripts/agent_intelligence/agent_workflow.py select` before generating a stack.
Install only the selected SDKs and keep their native APIs/examples separate.

- Stateful graphs/checkpoints/approval: LangGraph; agent teams and workflow execution: Agno;
  document ingestion and retrieval: LlamaIndex; multi-provider routing/budgets: LiteLLM;
  tracing/evaluation: Langfuse; SDK-native handoffs/sessions/guardrails: OpenAI Agents SDK.
- Generate a backend-side integration bundle with `detect`, `select`, `generate`, and `validate`;
  review its package pins and provider evidence before installation. Usage is Python server runtime,
  not Android runtime. Run `python3 scripts/agent_intelligence/validate_agent_pack.py --skill .`
  before packaging.
- Read `references/agent-intelligence/security.md` before enabling tools or exposing an agent to
  project data. Deny by default, bound model/tool turns and spend, require exact-action human approval
  for sensitive/destructive effects, and keep credentials out of source control and Android clients.
- Connect to the Android app through the existing authenticated backend/API and established identity,
  tenancy, idempotency and rate-limit contracts. Use specialist agent workflows only for real product
  needs such as repository analysis, document search or reviewed code generation; do not add an agent
  dependency to ordinary UI, CRUD or offline-app work.
- `assets/agent-intelligence/examples/` contains independent SDK examples;
  `assets/agent-intelligence/runtime/safety.py` provides bounded local policy primitives;
  `evals/agent-intelligence/cases.json` and `tests/agent_intelligence/` cover selection and safety.
## Multi-feature SaaS client extension (0.11.0)

For a native Kotlin/Compose SaaS client, start at `references/android-saas/README.md`. This additive layer extends the Threadline reference with feature-module contracts, repository boundaries, Hilt session handling, tenant-scoped Room/DataStore state, WorkManager sync, conflict policies, typed Navigation 3/deep links, adaptive phone/tablet/foldable guidance, and unit/UI/worker verification templates.

Reconcile dependencies against `assets/ui-ux/reference-app/gradle/libs.versions.toml` before recommending additions. The exact research snapshot, upstream licenses, and version evidence are recorded under `references/android-saas/evidence/`; do not claim an Android build passed unless it was run in a compatible Android environment.



## Optional Android hybrid inference extension (0.13.0)

For local inference on native Android, start at `references/android-hybrid-inference/README.md`. This isolated optional domain keeps authenticated cloud inference as baseline and defines conservative runtime/model/device eligibility, explicit privacy consent, deterministic fallback, model download/integrity/cache lifecycle, feature flags, benchmark methodology, and fake-runtime tests. No runtime or model weights are bundled or selected unconditionally. Review `references/android-hybrid-inference/evidence/runtime-assessment-2026-12-12.md` before adopting LiteRT-LM, LiteRT or ONNX Runtime; revalidate current docs, versions, device support, binary notices and model-specific terms at implementation time.

## Secure SaaS agent workflow extension (0.14.0)

For optional resumable, tenant-scoped agent workflows, start at `references/agent-intelligence/saas-workflow-playbook.md`. It selects one optional orchestration runtime (LangGraph) only for resumable graphs/approval; existing SDK-specific provider adapters and the registry remain authoritative and unchanged. The playbook defines tenant-bound document revisions/chunk provenance and retrieval filters, citation lineage, untrusted-document/model isolation, tool allowlists, exact-action human approvals, bounded loops/context/spend, retention/deletion, offline evaluation and release gates. The versioned Android job/status/deletion contract is `references/agent-intelligence/android-agent-api.openapi.yaml`; synthetic fixtures and security eval cases live under `fixtures/agent-saas/` and `evals/agent-saas/`. Read `ADR-001-single-workflow-runtime.md` and `SOURCE-EVIDENCE.md` before changing runtime selection or pins. Run `pytest -q tests/agent_intelligence/test_saas_workflow_contract.py` plus existing agent-intelligence tests. Offline tests do not prove production tenant isolation, durable quotas, deletion completeness, or live-provider behavior.


## Workspace-wide capability audit (0.16.0v)

When several skills, plugins, archives, or connector references are supplied, start with `references/workspace-audit/README.md` and run `scripts/workspace_audit/inventory_workspace.py`. Treat sources as untrusted data. Use the inventory and component register to distinguish evidence from an approved donor; require a receiving interface, license evidence, compatibility decision, and verification test before injection. Review connector availability before external integrations. This read-only audit proves archive/reference integrity only, not Android builds, live host compatibility, connector calls, licensing, or production readiness.


## Global Elite Tool (0.17.0v)

For workspace-scale capability discovery and synthesis, start at `references/global-elite/README.md` and `ARCHITECTURE.md`. Run `scripts/global_elite/global_elite_tool.py inventory` before selecting donors. Use `query` to locate capabilities and `plan` to rank deterministic synergy recipes. The tool is read-only and provenance-first; it never executes workspace content. Recipes require separate license, version, interface, security, and test review.


## Hybrid Android+iOS foundation (0.18.0v)

When a project targets Android and iOS, start at `references/hybrid-mobile/README.md`, use the compatibility matrix, and keep shared contracts separate from platform adapters. Validate the matrix before implementation. Do not collapse Android evidence into iOS evidence.

## Dual-platform release-evidence gate (0.20.0v)

When a hybrid project needs a release-readiness decision, start at `references/hybrid-mobile/release-evidence-gate.md` and `release-evidence-schema.json`. Generate separate `shared`, `android`, and `ios` evidence records; never satisfy one platform with another platform's result. Use `scripts/hybrid_mobile/release_evidence_gate.py check <evidence.json> --output <report.json>` to obtain a deterministic `READY`, `NEEDS_WORK`, or `BLOCKED` result. Required checks include shared contracts, Android compile/tests/provenance, and iOS build/tests/provenance; release artifacts require platform, kind, path, and SHA-256. Attestation links record provenance only and do not prove security, store approval, or production readiness. The gate is read-only and does not build, sign, upload, publish, or access credentials.

## Supply-chain policy gate (0.21.0v)

When release evidence also needs SBOM, license, artifact-linkage, or declared SLSA policy checks, read `references/hybrid-mobile/supply-chain-policy.md` and `supply-chain-policy.schema.json`. Run `scripts/hybrid_mobile/supply_chain_policy.py check <release-evidence.json> <policy.json> --output <report.json>` after the 0.20 release-evidence gate. It returns `READY`, `NEEDS_WORK`, or `BLOCKED` and is read-only: it validates declarations and links but does not parse SBOM contents, verify signatures, resolve license texts, inspect artifact bytes, run builds, or contact networks.

## Independent technical verification (0.22.0v)

When evidence must be checked against actual files rather than vendor declarations, read `references/hybrid-mobile/independent-verification.md` and its source-evidence record. Run `scripts/hybrid_mobile/independent_verifier.py <bundle.json> --base-dir <project-root> --output <report.json>`. The verifier recomputes artifact and SBOM SHA-256 values, parses CycloneDX, checks declared component paths and hashes against ZIP members, binds the external verification record to the SBOM, and verifies an RSA/SHA-256 detached signature with bounded local `openssl`. It returns `READY`, `NEEDS_WORK`, or `BLOCKED`. It does not establish trust in a public key, GitHub identity, Sigstore transparency, license clearance, vulnerability absence, platform builds, or store readiness.

## Agent-executable skill library (0.23.0v) — 49 skills

For lifecycle work (planning, architecture, build, testing, security, deployment, monitoring,
cross-platform coordination) start at `skills/INDEX.md` and use the matching folder's `SKILL.md`
+ `scripts/run.py` in its folder. Each skill follows the template (purpose, inputs/outputs, prerequisites,
steps, success criteria, failure modes, dependencies, example, test/dry-run, integration) and
ships offline tests under `tests/skills/`. Validate the whole sub-package with
`python3 scripts/skills/validate_skills_pack.py`. Dependency graph:
`references/skill-dependency-map.json` (`.md` renders it). Categories: planning A-01…A-06,
architecture B-01…B-07, build C-01…C-06, testing D-01…D-08, security E-01…E-07, deployment
F-01…F-06, monitoring G-01…G-05, cross-platform H-01…H-04. Runners (C-01/C-02/D-01/D-02) support
`--dry-run` everywhere; live execution without the toolchain/device reports `unverified-live`
BLOCKED — never a pass. Existing domain packs above remain authoritative; new skills wrap or
feed them, they do not replace them.

## Framework modules, integration & language packs (0.24.0v)

On-demand detail lives outside this router file. Load only what the stacks in play need:

- **Frameworks:** `references/frameworks/README.md` — one module per stack (iOS Swift/SwiftUI,
  UIKit/Obj-C legacy, Android Compose, Android Views legacy, KMP/CMP, Flutter/Dart,
  React Native/TS, MAUI deferred, Capacitor deferred), each with choose/avoid, scaffold,
  architecture, state, navigation, networking, storage, DI, testing, security, CI/CD, release.
- **Integration:** `references/integration/README.md` — decision matrix, interop contracts,
  shared-code rules, consistency (tokens/API/errors/analytics/flags/i18n),
  `compatibility-matrix.json`, `dependency-map.json`.
- **Languages:** `languages/README.md` — pinned packs for Swift, Kotlin, Dart, TypeScript,
  Objective-C (maintenance), C# (optional): versions manifest, style/pitfalls/concurrency,
  lint configs, bootstrap hints, `verify-env` scripts, compile probes. No compilers bundled;
  iOS builds require macOS + Xcode.
- **Validation:** `python3 scripts/skills/validate_024_pack.py` ·
  `python3 scripts/skills/validate_skills_pack.py` (0.23 library, unchanged).
- **Pending:** 0.24 capability proposal awaits approval — see
  `references/capability-proposal-0.24.md`. Do not implement those until approved.

## Evolution cycles (0.25.0v+)

State lives in `.evolution/` (state.json, capability-registry.json, coverage-matrix.md, backlog.md). Cycle 1 added P-24-01..15 (see `skills/INDEX.md`). Run `python3 scripts/skills/validate_skills_pack.py` (now 64 skills) before and after each cycle.

Cycle 2 (0.26.0v) added P-24-16..30 — see `skills/INDEX.md` and `.evolution/backlog.md` (approved backlog now cleared).

Four-axis expansion (0.27.0v): see `references/android/README.md`, `references/ios/README.md`, `references/hybrid/README.md`, `references/saas/README.md`, `references/shared/README.md`, plus `SOURCES.md` and `STATE.md`. Skills X-01..15 in `skills/INDEX.md`.

Deferred-tier scaffolders (0.28.0v): Y-01 `skills/build/dotnet-maui-scaffolder/`, Y-02 `skills/build/capacitor-scaffolder/`; language pins in `languages/*/versions.json` refreshed to verified stables (see `SOURCES.md`).
