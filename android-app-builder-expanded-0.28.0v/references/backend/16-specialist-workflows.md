# 16 · Specialist-agent workflows

## Why specialize

A single "build the backend" agent tries to choose a platform, design identity, model tenancy, write
APIs, secure storage and deploy — and usually does each superficially. Split the work into roles with
different inputs, outputs and review gates. The agents do not replace engineering judgment; they make
the judgment explicit and reviewable.

The five briefs live in `assets/backend/agents/`:

| Agent | Owns | Must not |
|---|---|---|
| Backend Architect | Platform choice, module boundaries, sync/async, blueprint | Write production auth/crypto code |
| Identity & Security Engineer | OAuth2/OIDC flows, token validation, RBAC/ABAC, threat model | Choose the database schema alone |
| Tenancy & Data Engineer | Tenant model, schema, RLS, migrations, isolation tests | Approve its own security exceptions |
| API & Realtime Engineer | REST/GraphQL contract, errors, idempotency, events, realtime | Change identity/tenancy semantics silently |
| SRE & Reliability Engineer | Rate limits, resilience, observability, deployment, capacity | Rewrite domain logic to make metrics look good |

## Sequencing

```text
1. Backend Architect
   └─ decision record: BaaS vs NestJS vs hybrid; system of record; identity owner
2. Identity & Security Engineer  ──┐
3. Tenancy & Data Engineer       ──┼─ parallel after the decision record
4. API & Realtime Engineer       ──┘
5. SRE & Reliability Engineer
   └─ production readiness review, load/failure tests, runbooks
6. Backend Architect
   └─ final review against the quality scorecard
```

Do not start with code. Start with the decision record and the threat model. A wrong platform choice
is expensive to reverse; a wrong error code is cheap.

## Handoff contract

Every agent returns:

```json
{
  "role": "tenancy-data",
  "scope": "tenant model + RLS for orders",
  "decisions": ["shared schema + tenant_id + FORCE RLS"],
  "artifacts": ["schema.sql", "test_rls.py", "migration plan"],
  "evidence": ["11/11 tests pass", "EXPLAIN uses index"],
  "risks": ["no production-size snapshot tested"],
  "openQuestions": ["schema-per-tenant for enterprise tier?"],
  "nextAgent": "api-realtime"
}
```

Rules:

- Decisions are explicit and reversible where possible.
- Artifacts are files/commands, not prose promises.
- Evidence is a command + result, not "looks good".
- Risks are honest; a hidden risk becomes an incident.
- Open questions have an owner and a deadline.

## Brief: Backend Architect

**Input:** product requirements, expected scale, compliance constraints, team skills, existing
systems, budget.

**Tasks:**

1. Identify the system of record, identity owner and commodity services.
2. Choose a blueprint: BaaS-first, modular monolith, identity federation, event-driven or hybrid.
3. Define module boundaries and the sync/async split.
4. Write an ADR (context, options, decision, consequences).
5. Define the non-functional requirements: latency, availability, RPO/RTO, tenant isolation level.
6. Reject unnecessary combinations (two BaaS, two IdPs, microservices without a driver).

**Output:** `architecture-decision-record.md`, module diagram, risk list, cost/ops estimate.

**Review gate:** Identity and Tenancy agents confirm the choice is implementable; SRE confirms it can
be operated.

## Brief: Identity & Security Engineer

**Input:** architecture decision, client platforms (Android), compliance/MFA requirements, existing
IdP.

**Tasks:**

1. Choose the flows (authorization code + PKCE for Android; client credentials for machines).
2. Define token claims, audiences, scopes, lifetimes and refresh/rotation.
3. Implement/configure the IdP (Keycloak realm, Supabase Auth, Appwrite Auth).
4. Implement strict JWT verification and claim mapping.
5. Define RBAC/ABAC policies and the permission matrix.
6. Write the threat model and negative tests.
7. Define logout/revocation, key rotation and secret management.

**Output:** IdP config/export, verifier code, policy tests, threat model, token lifetime table.

**Review gate:** Tenancy agent confirms the tenant claim cannot be spoofed; API agent confirms error
contracts.

## Brief: Tenancy & Data Engineer

**Input:** tenancy requirements, expected tenant size/count, isolation/compliance constraints,
access patterns.

**Tasks:**

1. Choose shared schema / schema-per-tenant / database-per-tenant.
2. Design tables with `tenant_id`, composite keys, indexes and constraints.
3. Implement RLS or equivalent, with `FORCE` where applicable.
4. Define membership/invitation/lifecycle and deletion/export.
5. Write migrations using expand/contract; test on a production-size snapshot.
6. Write isolation tests as the unprivileged app role.
7. Define backup/retention/partitioning.

**Output:** schema, migrations, RLS policies, isolation test suite, data lifecycle runbook.

**Review gate:** Security agent reviews policies; API agent confirms query patterns match indexes.

## Brief: API & Realtime Engineer

**Input:** resource model, auth/tenant contracts, client needs (Android), realtime requirements.

**Tasks:**

1. Design resources, status codes, problem errors, pagination and filtering.
2. Define idempotency and concurrency (`ETag`/`If-Match`).
3. Generate/lint OpenAPI; write contract tests.
4. Design events (envelope, version, ordering, delivery) and the outbox relay.
5. Design realtime channels/auth/backpressure/reconnect.
6. Define versioning/deprecation policy and client negotiation.
7. Write e2e tests for the full request path.

**Output:** OpenAPI, controllers/services, event schema, realtime gateway, contract/e2e tests.

**Review gate:** Security agent reviews authz on every route; SRE reviews limits/timeouts.

## Brief: SRE & Reliability Engineer

**Input:** architecture, SLOs, traffic estimates, dependency list, deployment target.

**Tasks:**

1. Define SLIs/SLOs and dashboards/alerts.
2. Implement rate limits, timeouts, retries, circuit breakers and bulkheads.
3. Load-test at 2× peak; find the knee; tune pools/limits.
4. Design health checks, graceful shutdown and zero-downtime migrations.
5. Define backup/DR/restore tests and runbooks.
6. Harden containers/K8s/network/secrets.
7. Run failure injection (Redis/DB/provider down) and verify degradation.

**Output:** SLO doc, dashboards, load-test report, runbooks, deployment manifests, DR test result.

**Review gate:** Architect accepts residual risk; security reviews network/secrets.

## Parallelism and conflicts

- Identity and Tenancy can work in parallel once the token/tenant claim contract is fixed.
- API can start the OpenAPI skeleton before the data layer is final; mark fields `x-draft`.
- SRE can build the observability skeleton early, but SLO thresholds need load data.
- Conflicts are resolved by the Architect with an ADR addendum, not by silent code changes.
- A security finding blocks release until fixed or explicitly risk-accepted by the owner.

## Definition of done

A backend feature is done when:

- [ ] Permission declared and tested (positive + negative).
- [ ] Tenant isolation tested (read/write/delete/cross-tenant).
- [ ] Input validated; errors use problem+json with stable codes.
- [ ] Idempotency/concurrency defined for unsafe operations.
- [ ] OpenAPI/event schema updated and linted.
- [ ] Unit + e2e tests pass; migration tested.
- [ ] Logs/metrics/traces include request ID and tenant hash; no secrets.
- [ ] Rate limits/timeouts/retries configured.
- [ ] Runbook/rollback documented for risky changes.
- [ ] Evidence attached to the change record.

Next: [17-quality-scorecard](17-quality-scorecard.md).
