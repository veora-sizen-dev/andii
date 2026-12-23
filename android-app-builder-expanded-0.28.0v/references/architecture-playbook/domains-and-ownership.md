# Core domains and ownership

Each domain has one authoritative writer. Other stores are projections, caches or reconciled copies. Cross-domain updates use commands or events, never shared-table mutation.

| Domain | Canonical entities | System of record | Owner | Consumers / notes |
|---|---|---|---|---|
| Identity | user subject, credentials, sessions, verification | external identity provider | Identity adapter | API auth; local user profile is a projection |
| Tenant/workspace | tenant, workspace, membership, role, policy | workspace DB | Workspace/access module | All tenant-scoped reads/writes |
| Plans/entitlements | plan, price reference, grant, limit, effective entitlement | billing provider for commercial facts; entitlement DB for evaluated grants | Billing adapter + entitlement module | Never trust client plan claims |
| Sessions/messages | session, message, sequence, visibility | conversation DB | Session/message module | Message content is tenant data; event stream is not the source of truth |
| Prompts | prompt family, version, publication, variables | prompt/policy DB | Prompt policy module | Immutable published versions; redact secrets |
| Tools | tool definition, risk class, scope, approval | tool registry/policy DB | Tool policy module | Execution adapter is not owner of authorization |
| Files | file metadata, object key, scan/quarantine state | file metadata DB + object storage bytes | File service | Signed URL is capability, not ownership |
| Usage ledger | reservation, consumption, adjustment, reconciliation | append-only ledger DB | Usage ledger | Finance exports are projections; no destructive updates |
| Jobs | job, attempt, lease, retry, dead-letter state | job DB + queue | Job runtime | At-least-once delivery; handlers idempotent |
| Audit events | security, access, approval, support, billing facts | append-only audit store | Audit/support plane | Immutable, redacted, retention controlled |
| Support operations | case, grant, note, resolution | support DB | Support plane | Break-glass access is time-boxed and audited |

## Ownership rules

1. **Identity:** the identity provider authenticates; the application maps the stable subject to a user and never becomes a second password authority.
2. **Billing:** the billing provider is authoritative for payment/subscription lifecycle; webhooks are verified, deduplicated and reconciled. The entitlement module computes effective access for product decisions.
3. **AI execution:** the execution coordinator is authoritative for orchestration state, budgets, provider routing and tool authorization. Providers are dependencies, not business owners.
4. **Deletion:** workspace deletion creates a durable deletion job; each domain acknowledges completion or a compensating/manual review state. Do not claim deletion after only deleting an index row.
5. **Read models:** Android, search indexes, analytics and dashboards subscribe to facts and may be stale. They never mutate canonical domain records.

## Dependency direction

Identity → access context → entitlements → session command → policy → execution → usage/audit. Files may be referenced by sessions, but file service owns bytes and scan state. Support may read through audited query interfaces, never by bypassing domain authorization. Billing webhooks may update billing/entitlements only; they cannot directly mutate messages or execution.

## Minimum aggregate invariants

- Membership role changes are versioned and become effective at a defined timestamp.
- Message sequence is monotonic per session; duplicate command IDs return the original result.
- Entitlement evaluation is deterministic for `(workspace, subject, feature, effective_at)`.
- Usage reservation cannot exceed the hard budget; finalization may add an adjustment but never erase history.
- Job lease ownership is explicit; stale workers cannot commit a newer attempt.
- Audit event IDs are unique and event payloads contain no provider secret or unnecessary raw prompt.
