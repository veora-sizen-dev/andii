# Next-Step Handoff — Android App Builder 0.10.0

## Current state

The 0.10.0 additive architecture playbook is under `references/architecture-playbook/`. Start with its README, then inspect C4/trust views, domain ownership, contracts, failure/versioning, ADR template and dependency map. Existing backend, UI/UX and agent-intelligence packs remain authoritative for their implementation domains.

## Added references

- `references/architecture-playbook/README.md`
- `references/architecture-playbook/c4-views.md`
- `references/architecture-playbook/domains-and-ownership.md`
- `references/architecture-playbook/contracts/openapi.yaml`
- `references/architecture-playbook/contracts/asyncapi.yaml`
- `references/architecture-playbook/contracts/domain-envelope.schema.json`
- `references/architecture-playbook/failure-modes-and-versioning.md`
- `references/architecture-playbook/adr-template.md`
- `references/architecture-playbook/dependency-map.json`
- `evals/architecture/cases-0.10.0.json`
- `scripts/architecture/validate_playbook.py`

## Verification boundary

Run `python3 scripts/architecture/validate_playbook.py`. Then validate JSON/YAML contracts with available offline tooling and run `unzip -t` plus `scripts/audit/verify_preservation_0_9.py` against the uploaded 0.9.0 archive. These checks prove package/reference integrity only. No Android SDK, provider, broker, billing, deployment, load, security or production deletion test was run.

## Continue safely

1. Select one backend adapter and bind the representative OpenAPI/AsyncAPI contracts to it; do not create a second identity or billing owner.
2. Generate consumer/provider contract tests and run them against disposable fixtures.
3. Add Android capability discovery, offline outbox reconciliation and release evidence.
4. Implement durable AI approval, hard budgets, retention/deletion acknowledgements and redacted audit traces.
5. Re-review provider/API/spec versions before upgrading.

## Non-regression

Do not remove or flatten prior source archives or domain packs. New architecture references are additive. ADR history and published schemas are immutable; supersede them with new versions rather than editing historical decisions.

## 0.14.0 continuation — secure SaaS agent workflows

Start with `references/agent-intelligence/saas-workflow-playbook.md`, `ADR-001-single-workflow-runtime.md`, `SOURCE-EVIDENCE.md`, and `android-agent-api.openapi.yaml`. Keep the existing registry and all provider adapters/examples unchanged; LangGraph is an optional single orchestrator only for resumability/approval. Run the 0.14.0 offline test and compare archive members against the uploaded 0.13.0 source. Highest-priority implementation evidence still missing: tenant RLS/vector filter negative tests, durable approval replay/expiry under concurrency, atomic cross-worker spend caps, and end-to-end source-plus-derived deletion. Do not call offline fixture tests production isolation or live-provider validation.


## 0.15.0 continuation — PostgreSQL-backed NestJS productionization

Start at `references/backend/nestjs-production/README.md`, then read `ADR-001-job-runtime.md`, `SOURCE-EVIDENCE.md`, the two versioned migrations, and `tests/README.md`. Preserve the original `assets/backend/reference-service/` demo and its in-memory stores; they remain explicitly non-production. Do not add both BullMQ and Temporal: BullMQ alone is the chosen reference, with PostgreSQL outbox as dispatch intent and at-least-once semantics.

Offline checks run from package root: the `validate_production_reference.py` script, Python `unittest` discovery under the reference's `tests/`, and `bash -n` on both guarded scripts. The SQL/restore scripts were not run because no PostgreSQL client/server is present; do not install/connect automatically. They require an operator-provisioned isolated disposable environment, explicit confirmation flags, and the expected non-owner roles. The SQL harness is one-run against freshly recreated `*_test` DB, as the deterministic producer commits fixture IDs.

Outstanding evidence: apply migrations on isolated PostgreSQL; review grants/functions/ownership with the target deployment roles; execute two-tenant RLS/idempotency/lease SQL checks and backup/restore smoke; compile and exercise actual Nest provider adapters and BullMQ outbox relay against pinned dependencies; conduct workload, concurrency, recovery and security review. Never treat the scaffolding or offline model as production implementation or tenant-isolation evidence.


## 0.16.0v continuation

Start at `references/workspace-audit/README.md`; inspect the inventory, component register, and connector ledger. Run `scripts/workspace_audit/inventory_workspace.py` on any new workspace. All 14 current packages passed static ZIP checks and no source was executed. Before the next injection, choose one candidate, confirm license and compatibility, define its interface, add an evaluation case, and update the claim ledger.


## 0.17.0v continuation — Global Elite Tool

Run `python3 scripts/global_elite/global_elite_tool.py inventory <workspace> --output <graph.json>`. Use `query` for capability discovery and `plan` for deterministic recipe ranking. Review `references/global-elite/ARCHITECTURE.md` before extending vocabulary or recipes. The six recipes are architectural proposals; choose one, verify licenses and versions, define its receiving interface, add integration fakes/evals, and update the claim ledger before production-oriented implementation.


## 0.18.0 hybrid continuation

Start at `references/hybrid-mobile/README.md`, then inspect `compatibility-matrix.json`, `architecture.md`, and `source-evidence.md`. Run `python3 scripts/hybrid_mobile/validate_contract.py references/hybrid-mobile/compatibility-matrix.json`. Keep Android and iOS evidence separate. tests/hybrid_mobile/test_contract.py


## 0.19.0 hybrid continuation

Start at `references/hybrid-mobile/README.md`, then inspect `compatibility-matrix.json`, `architecture.md`, and `source-evidence.md`. Run `python3 scripts/hybrid_mobile/validate_contract.py references/hybrid-mobile/compatibility-matrix.json`. Keep Android and iOS evidence separate. tests/hybrid_mobile/test_project_tool.py

## 0.20.0v continuation — release evidence

Start with `references/hybrid-mobile/release-evidence-gate.md`, `release-evidence-schema.json`, and `release-evidence-source-evidence.md`. Generate a bundle from independent shared, Android, and iOS CI jobs, then run `python3 scripts/hybrid_mobile/release_evidence_gate.py check evidence.json --output report.json`. Treat `READY` as a static evidence decision only; it is not a store, security, device, or production approval. Verify attestation references separately with an authorized GitHub workflow/CLI. Keep signing credentials external.

## 0.21.0v continuation — supply-chain policy

Read `CAPABILITY_REGISTRY.md`, `PERMISSIONS.md`, and `references/hybrid-mobile/supply-chain-policy.md`. Run `python3 scripts/hybrid_mobile/supply_chain_policy.py check templates/hybrid-mobile/supply-chain.example.json templates/hybrid-mobile/supply-chain.policy.json --output /tmp/supply-chain-report.json`. Treat `READY` as static policy conformance only. Next work requires authorized CI for actual SBOM parsing, attestation verification, and Android/iOS release evidence.

## 0.22.0v continuation — independent verification

Run `python3 scripts/hybrid_mobile/independent_verifier.py templates/hybrid-mobile/independent-verification.example.json --base-dir . --output /tmp/independent-verification.json`. Inspect `verified.artifacts`, `verified.ssboms`, `verified.components`, and `verified.signatures`. Use `gh attestation verify` separately for GitHub actor/repository/predicate identity. Never treat the local public key as trusted merely because RSA verification succeeds.

## 0.23.0 continuation — agent-executable skills

Start at `skills/INDEX.md`; validate with `python3 scripts/skills/validate_skills_pack.py`.
Runners default to honest dry-run/unverified-live behaviour. Next: live verification on
macOS+JDK, then F-01/F-04 credentialed lanes. Do not flatten skills/ into the root SKILL.md.

## 0.24.0 continuation — frameworks & languages

Start at `references/frameworks/README.md`, then `references/integration/README.md`, then `languages/README.md`.
Validate: `python3 scripts/skills/validate_024_pack.py`. Phase 5 capabilities await approval (`references/capability-proposal-0.24.md`).
