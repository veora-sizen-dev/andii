# Backend Specialist-Agent Workflows

This workflow composes existing specialist identifiers and routing. Keep the `backend-data`, `security-reviewer`, `testing-release`, `product-architect` and `orchestrator` contracts stable; do not create a duplicate agent for the same responsibility. Trigger backend-data for API, database, auth, tenant, billing, storage or hosting changes. Add security-reviewer for any auth/token, tenant isolation, permissions, secrets, webhook, realtime, file, public endpoint or privileged DB work. Include testing-release for any implementation change.

## Standard sequence

1. **Product architect / orchestrator — scope and contract.** Record app context, data classification, roles, tenant model, API style, availability/recovery needs, selected deployment and decision owner in project profile. Identify assumptions; do not start with a vendor name.
2. **Backend-data — architecture and implementation.** Produce flow/data diagram, API/schema/migration, token-validation boundary, tenant membership/policy model, queue/realtime/storage decision, dependency choices, scale/deployment design and runnable code plan. Cite official version-specific docs.
3. **Security-reviewer — adversarial design review.** Independently challenge authn/authz separation, tenant-derived context, object-level authorization, RLS/grants, secret exposure, redirect/OIDC flow, rate limits/proxy, file/upload, webhook replay, realtime disclosure, cache/queue isolation, logs, deployment network/IAM and recovery. Return blockers and negative tests.
4. **Backend-data — remediation.** Resolve each critical/high issue or document an explicit accepted risk and compensating control. Do not silence or downgrade an unresolved blocker.
5. **Testing-release — verification.** Run unit + integration + contract checks and tenant-escape negative tests; report exact commands, environment, output, limitations and rollback/release gate.
6. **Orchestrator — consolidate.** Verify artifacts exist and schemas pass, update project profile/change log, link evidence, record unresolved questions and next actions. Stop if the API contract, tenant invariant or security test fails.

## Handoff contract

Return a structured record with:

```yaml
status: proposed | ready_for_review | blocked | verified
backend_shape: baas | application_framework | identity_provider_plus_api | hybrid
provider_decisions: []
api_contract: path-or-inline-summary
identity: issuer/audience/client-flow/token-lifecycle
authorization: roles-scopes-object-policy
tenant_invariant: explicit
storage_realtime_jobs: decision-and-trust-boundaries
security_findings: [{severity, finding, evidence, remediation, test}]
verification: [{command, result, evidence_path}]
known_limits: []
rollback_and_ops: summary
```

Never place tokens, secrets, actual customer data, or unredacted production traces in this record. A `verified` status requires observed test output, not analysis-only review.

## Security test matrix (minimum for tenant-aware backend)

- Identity: bad signature, wrong issuer/audience, expired/not-yet-valid token, invalid state/nonce, refresh replay/revocation.
- Authorization: anonymous, wrong role/scope, non-member, revoked/suspended member, owner/admin/member/viewer allowed and denied cases.
- Tenancy: tenant A attempts list/search/read/update/delete/bulk/export/download/subscribe against tenant B; include guessed IDs, pagination, cache hit, queue worker and retry.
- Input/abuse: invalid schema, mass assignment, oversized body/upload, traversal/object-key substitution, rate-limit burst from spoofed forwarded IP, GraphQL depth/cost where applicable.
- Side effects: forged/replayed/duplicated webhook; idempotency collision; retries/dead-letter; realtime duplicate/out-of-order event; revoked membership during live connection.
- Operations: secret scanning, migration safety, dependency review, backup restore drill, health/readiness and redacted logs.

## Backend-data task prompt template

> Design/implement the backend for `<feature>` using existing project contracts. First read `references/backend-architecture.md`, `backend-implementation-recipes.md`, `backend-repository-evidence.md`, current `backend.md` and relevant database/DevOps guides. Preserve existing interfaces unless the migration is explicit. Derive tenant context from verified identity/current membership; enforce on every read/write/storage/job/event; write negative cross-tenant tests. Pin current official docs and dependency versions. Never embed server secrets in Android. Return the handoff contract above and exact commands/output; mark untested claims as unverified.

## Security-reviewer task prompt template

> Review `<diff/design>` adversarially, focusing on authentication versus authorization, tenant/object isolation, OAuth/OIDC client type and token validation, RLS/grants, secrets/logging, limits/proxy trust, webhooks, storage, queues/cache, realtime, deployment and recovery. Do not accept UI checks or route-only roles as data isolation. Identify concrete exploit paths and required negative tests; separate critical/high/medium findings and cite paths/evidence. Do not claim a clean bill of health without running appropriate tests.
