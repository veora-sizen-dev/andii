# Background-job choice: BullMQ or Temporal

| Dimension | BullMQ (selected, one backend at a time) | Temporal Java SDK (not selected) |
|---|---|---|
| Runtime fit | Native TypeScript/Node package fits the existing NestJS service/worker ecosystem | Requested candidate is the Java SDK; requires Java worker/runtime and cross-language boundary |
| Persistence | Current BullMQ docs list Redis and PostgreSQL backends; PostgreSQL is the reference default to minimize new infrastructure, subject to performance tests | Temporal service persists workflow history; brings additional service/database/operations boundary |
| Delivery | At-least-once; a worker may repeat on crash/lock loss, so side effects must be idempotent | Durable workflow replay/activities suit long-lived orchestrations; activity side effects still require idempotency |
| Transactional outbox | App writes business/job/outbox together, then relay submits BullMQ job; queue acceptance and DB ack can be separated/crash; leases, stable IDs and consumer dedup close gaps but not exactly-once | Workflow start must also be connected to the business transaction via outbox/start relay; Temporal does not remove that dual-write problem |
| Operational footprint | Smaller fit for ordinary async jobs; monitor DB queue workload (or Redis if a future measured ADR selects that backend), workers, retries and failed jobs | More suitable when durable timers, human waits, workflow history, replay, compensation and multi-day orchestration justify dedicated workflow infrastructure |
| Default | **Choose BullMQ only.** Do not install Temporal or Redis queue backend by default. | Reconsider only with measured requirements and a superseding ADR. |

## Policy defaults in this reference

- Maximum 5 worker attempts; exponential backoff from 1 second, cap 15 minutes, jitter, no retries for classified permanent failures.
- Deduplicate producer requests with unique `(tenant_id, job_type, dedupe_key)` and use the durable UUID as queue job ID; keep consumer-side idempotency/inbox too.
- Preserve permanent failure as a DB `dead_letter` state plus retained queue diagnostics; alert and require an audited operator replay decision.
- Outbox leases default 30 seconds with heartbeat extension; job lease must be renewed at a rate safely inside its TTL. Use fencing tokens, not only owner names.
- Cancellation is a persisted request, removes only waiting/delayed queue entries when supported, and is cooperative for active work. Never promise rollback of already committed side effects.
- Completed job metadata retention defaults 7 days, failed/dead-letter 30 days; adjust for least-data retention rules and regulatory holds. Queue retention must not erase evidence before DB reconciliation.
- Emit redacted structured logs, trace context and bounded-cardinality metrics for pending age, attempts, runtime, lease expiry, failures, cancellations and dead letters. Never use tenant IDs as metric labels.

These are design defaults, not verified BullMQ configuration code or measured SLOs. Pin versions and confirm each option against the chosen release before deployment.
