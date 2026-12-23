# C4, trust boundaries, and deployment

The views follow the C4 hierarchy: context, containers, components, with dynamic and deployment views as supporting diagrams. Keep diagrams as code where possible; Structurizr DSL is an optional representation, not a runtime dependency.

## Context view

**Person — End user:** signs in, selects a workspace, sends messages, uploads files, reviews tool approvals, and manages plan usage.

**Person — Workspace administrator:** manages members, roles, workspace policy, retention and integrations.

**Person — Support operator:** investigates incidents and account/workspace issues through an audited support plane.

**Software system — Global AI SaaS:** Android client plus provider-neutral backend that manages identity context, workspaces, entitlements, AI sessions, files, jobs, usage and auditability.

**External systems:** identity provider (authentication and subject lifecycle), billing provider (subscription/payment facts), model/tool providers (execution dependencies), object storage, message broker, push provider, observability/SIEM and email provider.

Relationships: Android calls the API gateway over TLS; the gateway delegates to domain modules; AI execution calls providers only from a server-side trust zone; billing webhooks enter through a verified adapter; support actions enter through a separate audited path.

## Container view

| Container | Responsibility | System of record | Key boundary |
|---|---|---|---|
| Android app | UI, local cache, offline queue, secure token handling | local projection only | Untrusted client |
| API gateway/BFF | auth context, rate limits, idempotency, DTO shaping | none | Public edge |
| Identity adapter | OIDC token verification and subject mapping | identity provider | Identity boundary |
| Workspace/access module | tenants, workspaces, memberships, roles, policies | workspace database | Tenant boundary |
| Catalog/entitlements module | plans, grants, feature limits, effective entitlements | billing catalog + entitlement DB | Commercial boundary |
| Session/message module | AI sessions and durable messages | conversation DB | Tenant boundary |
| Prompt/tool policy module | versioned prompts, allowlisted tools, approvals | policy DB | AI control boundary |
| AI execution coordinator | budgets, routing, model/tool calls, resumability | execution/job DB + provider records | Provider boundary |
| File service | upload intents, metadata, malware/quarantine status, signed URLs | metadata DB + object storage | Data boundary |
| Usage ledger | append-only usage/cost entries and reconciliation | ledger DB | Financial/audit boundary |
| Job/worker runtime | async work, retries, schedules, dead letters | queue + job DB | Worker boundary |
| Audit/support plane | immutable audit events, support cases, break-glass workflow | audit store | Privileged boundary |
| Event broker/outbox | durable publication and replay | outbox + broker | Messaging boundary |

## Component view — AI request path

1. `MessageCommandController` authenticates the subject and requires `Idempotency-Key`.
2. `WorkspacePolicy` resolves membership, role, data-region and effective entitlements.
3. `SessionWriter` appends the user message with an optimistic sequence and emits `ai.session.message.accepted` through the outbox.
4. `ExecutionCoordinator` creates a bounded job, reserves usage, chooses an allowed provider/model, and persists a redacted execution plan.
5. `ToolPolicy` evaluates each tool call against workspace policy, user role, approval state, input limits and risk class.
6. `ProviderAdapter` executes behind a provider-neutral interface; raw provider payloads stay server-side and are redacted before persistence.
7. `MessageProjector` writes assistant/tool messages and publishes progress events; `UsageReconciler` finalizes actual usage.
8. `AuditWriter` records security, approval, support and billing-relevant facts without storing unnecessary content.

## Trust boundaries

- **B0 device boundary:** Android storage, logs, screenshots and rooted-device risk. Store only short-lived tokens/refresh material using platform secure storage; treat cached content as compromiseable.
- **B1 public edge:** untrusted network and client input. Enforce TLS, request size, auth, replay/idempotency, abuse limits and RFC 9457-style errors.
- **B2 tenant boundary:** cross-workspace access is denied by default in application policy and database/RLS where supported. Never infer tenant from a mutable header.
- **B3 privileged support boundary:** support impersonation is prohibited by default; use time-boxed, resource-scoped grants, reason codes, approval and immutable audit.
- **B4 provider boundary:** provider credentials and prompts may leave the service only under configured data-processing policy; providers cannot call back into tenant APIs with ambient authority.
- **B5 data plane:** object storage, databases, broker and backups require encryption, retention, deletion propagation and region policy.

## Deployment topology

Global DNS/CDN/WAF → regional API gateways → stateless API/BFF instances → private domain services/workers. Each region has a tenant-aware relational primary, read replicas, encrypted object storage, cache, broker and dead-letter queue. AI execution workers run in a restricted egress subnet with provider adapters and secret manager access. Audit/ledger data uses stronger retention and append-only controls. Observability exports redacted metrics/traces/logs to a separate operations account.

Choose active-active only when conflict resolution, data residency and billing reconciliation are proven. Otherwise use regional primaries with explicit failover and read-only degradation. Android must tolerate endpoint changes, delayed events, duplicate events and offline operation.

## Diagram review checklist

Every view names owner, data classification, trust zone, protocol, failure behavior and source of truth. Relationships are directional. If a diagram cannot answer “who may mutate this fact?” it is incomplete.
