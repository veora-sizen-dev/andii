# Global AI SaaS Android Architecture Playbook — 0.10.0

This additive reference layer defines a production-oriented, provider-neutral architecture for a global AI SaaS Android application. It is intentionally a decision aid, not a replacement for the existing backend, UI/UX, or agent-intelligence packs.

## Use this layer when

Use it to establish system boundaries, ownership, contracts, event flows, operational failure behavior, and architecture decisions before implementation. Then follow the existing scoped guidance:

- Android/UI/UX implementation: `references/ui-ux/README.md` and the nearest source-material skill.
- SaaS/API/identity/tenancy: `references/backend/README.md` and `references/backend/01-service-architecture.md` through `18-limitations.md`.
- Server-side AI workflows and tool safety: `references/agent-intelligence/README.md`, `registry.json`, and `security.md`.
- Evidence and production-readiness limits: `audit/CLAIM-LEDGER-0.9.0.json` and `audit/GAP-MATRIX-0.9.0.md`.

## Reading order

1. `c4-views.md` — context, containers, components, deployment and trust boundaries.
2. `domains-and-ownership.md` — bounded contexts and one system of record per domain.
3. `contracts/openapi.yaml` and `contracts/asyncapi.yaml` — representative HTTP and event contracts.
4. `failure-modes-and-versioning.md` — reliability, degradation and compatibility rules.
5. `adr-template.md` — record irreversible decisions without mutating history.
6. `dependency-map.json` — allowed dependency direction and ownership checks.
7. `../schemas/domain-envelope.schema.json` — canonical event envelope.

## Non-duplication rule

This playbook specifies seams and invariants. It does not restate Compose patterns, backend adapter choices, provider SDK APIs, or agent safety implementation. A concrete project must select one identity owner, one billing authority, and one AI execution authority and then bind those choices to the existing pack contracts.

## Architecture invariants

- The verified identity token is authoritative; client headers are routing hints only.
- Every request is tenant/workspace scoped, and every retryable write has an idempotency key.
- Identity owns authentication and subject lifecycle; billing owns commercial state; AI execution owns model/tool orchestration. None is silently duplicated in another service.
- Usage is append-only and reconciled from authoritative execution/billing records; UI counters are projections.
- Events are immutable facts with stable IDs, tenant scope, correlation IDs, schema versions and replay policy.
- Android receives capability-shaped DTOs and never receives provider credentials, admin secrets or billing authority.
- A documented or tested-offline capability is not runtime production evidence; retain the existing evidence classes.

## Sources consulted

- C4 Model: https://c4model.com/
- Structurizr models-as-code: https://docs.structurizr.com/
- OpenAPI Specification: https://spec.openapis.org/oas/latest.html
- AsyncAPI Specification 3.1.0: https://www.asyncapi.com/docs/reference/specification/latest
- ADR guidance: https://github.com/architecture-decision-record/architecture-decision-record
