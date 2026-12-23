# NestJS modular-monolith productionization reference

**Status: productionization blueprint + runnable SQL/test harness, not a production-ready service.** This is a scoped addition to `assets/backend/reference-service/`; it does not rewrite that demo or claim its runtime stores have changed. The existing NestJS service remains an executable contract/demo whose order repository, idempotency/outbox/rate-limit stores and relay are in-memory. Its JWT validation, tenant guard, default-deny authorization, API/OpenAPI, idempotency contract and RLS examples remain the behavior to preserve when implementing the adapters below.

## Decision and scope

Keep the modular monolith. Add PostgreSQL-backed repositories behind existing Nest providers and transaction-owning application services. Use the tenant context already established by the verified JWT/guard; never accept a database tenant/principal value directly from an untrusted request. Make each business write, idempotency result, job-control row, and outbox event one PostgreSQL transaction. The outbox relay is a separately supervised process in the same deployable codebase, not a new domain microservice.

For ordinary asynchronous work choose **one queue engine: BullMQ**. The reference preference is BullMQ's current PostgreSQL backend to reuse the existing PostgreSQL operational boundary; do not add Redis or Temporal by default. BullMQ's current documentation describes TypeScript support and both Redis and PostgreSQL backends. Benchmark the pinned release and database workload before relying on that backend. If measured queue contention or throughput justifies Redis, use BullMQ with Redis while keeping PostgreSQL outbox as the source of publish intent; do not run BullMQ-Redis and BullMQ-PostgreSQL as two active queues. BullMQ jobs are at-least-once; handlers and side effects must be idempotent. The separate queue insert is not part of the business SQL transaction, even when both use PostgreSQL.

**Temporal is not selected.** Temporal has stronger durable workflow/history semantics for long-lived, multi-step orchestration and compensations, but the requested candidate is the Temporal **Java SDK** and the reference application is TypeScript/NestJS. Adopting that SDK would add a Java worker/runtime and Temporal service/operations boundary. Reconsider only with measured durable-workflow requirements and a superseding ADR; do not install both engines. See [ADR-001](ADR-001-job-runtime.md) and the cited source/version evidence in [SOURCE-EVIDENCE.md](SOURCE-EVIDENCE.md).

## Contents

- `migrations/`: Flyway-style immutable, ordered PostgreSQL SQL migrations. `V001` is the fresh-schema form of the existing RLS baseline. `V002` adds durable idempotency, job-control, and outbox relations.
- `snippets/`: transaction/pool and relay claim/lease contract examples; adapt and compile them against the chosen `pg` version before use.
- `tests/`: psql integration checks for tenant visibility, key uniqueness, atomic job/outbox persistence, and lease recovery/fencing.
- `fixtures/tenant-seed.sql`: synthetic fixture rows only; it must run only against a dedicated disposable database.
- `scripts/run_pg_integration.sh`: guarded harness. It requires explicit consent variables, a database name ending `_test`, three separate runtime URLs, and a pre-existing migrated disposable database. It never creates, resets, truncates, or drops a database.
- `scripts/backup_restore_smoke.sh`: guarded backup/restore test, with restore into a new uniquely named disposable database and cleanup limited to the database that the script itself created.
- `scripts/job_policy_model.py` and `tests/test_job_policy_model.py`: deterministic offline policy-model tests. These are not a BullMQ integration test.
- `scripts/validate_production_reference.py`: offline structure/contract checks; these do not execute PostgreSQL.

## Database bootstrap and migration discipline

Use the SQL in a new blank disposable/staging database first. Bootstrap the following distinct roles through the database administrator, outside the migrations; use secret-manager-managed credentials for LOGIN roles and do not embed credentials in SQL or this archive:

- `saas_schema_owner`: `NOLOGIN`, not superuser, no `BYPASSRLS`; owns application schema objects. The migration identity must be authorized to assume it.
- `saas_policy_owner`: `NOLOGIN`, not superuser, no `BYPASSRLS`; has only the membership-table `SELECT` needed by the hardened security-definer membership helper. Its RLS policy is explicit.
- `saas_app`: service login (or a non-login group with a dedicated login member), not an object owner, not superuser, no `BYPASSRLS`.
- `saas_outbox_worker`: separate relay login/group, not an object owner, not superuser, no `BYPASSRLS`; may read/claim only the outbox table, whose payloads must be minimal and non-sensitive.
- `saas_job_worker`: separate worker login/group, not an object owner, not superuser, no `BYPASSRLS`; may read/update only job-control fields. Worker business-data reads use a separate transaction with the persisted tenant/principal context and normal tenant RLS.

Never use the application/worker role to run migrations. Verify role attributes and object ownership after deployment. PostgreSQL superusers and `BYPASSRLS` roles bypass RLS; table owners normally bypass it unless `FORCE ROW LEVEL SECURITY` is enabled. Forced RLS still does not constrain superusers or `BYPASSRLS` roles.

Flyway naming is used as an example, not as a new runtime dependency. For an empty database apply `V001` then `V002`. For a database that already has the existing `schema.sql` applied, first audit its exact objects, privileges, functions, and RLS policies; only then record a Flyway baseline at version 1 and apply `V002`. Never enable `baselineOnMigrate` indiscriminately on an unknown database. Versioned migrations are immutable once deployed: fix forward in a new version. Review lock duration, transaction behavior, rollback/recovery plan, and production-sized data before release. `V001` is a bootstrap reference, not a safe retrofit script for populated production systems.

### Connection and transaction policy

Use one process-wide `pg.Pool` per credential/purpose, injected as a singleton; never construct a pool per request. Set `max`, acquisition timeout, idle timeout, statement timeout, idle-in-transaction timeout, keepalive, and TLS verification explicitly. Size the total connection budget across web replicas, job workers, relay, migrations, monitoring and failover headroom below the provider's effective connection limit. Prefer managed pooling; if using PgBouncer transaction pooling, verify transaction-local settings and driver prepared-statement behavior with that exact configuration. Migrations use a separate, low-concurrency connection.

For every tenant request or job data transaction: acquire one `PoolClient`, `BEGIN`, call parameterized `set_config('app.tenant_id', $1, true)` and `set_config('app.user_id', $2, true)`, execute all repository queries through that same client, then `COMMIT` or `ROLLBACK` and release in `finally`. The third argument `true` scopes each setting to the transaction; never use session-level `SET` on pooled connections. No query in a multi-step write may escape to `pool.query`. Use parameterized SQL and short transactions. Read the complete runnable-style contract in `snippets/pool-and-tenant-transaction.ts`.

The existing GUC-based RLS contract is defense-in-depth against forgotten tenant predicates and accidental cross-tenant access. A database credential capable of arbitrary SQL can set those custom GUCs itself; RLS with caller-set GUCs alone is not a defense against a fully compromised application DB credential or SQL injection. Keep SQL parameterized, restrict DB grants, protect credentials, and use stronger signed-context/role-per-tenant designs if that threat is in scope. The integration checks below prove behavior for the two configured tenant contexts; they are not penetration-test evidence and are not a penetration test.

### Repository transaction contract

Replace each in-memory repository via a Nest provider token, not a controller rewrite. Domain services own the unit-of-work boundary. A create operation must: (1) validate and authorize using the existing service policy; (2) begin a transaction and set RLS context; (3) insert/lock the `(tenant_id, actor_id, route_key, idempotency_key)` record, compare the canonical request digest on conflict, and return the committed response for an exact replay or 409 for a digest mismatch; (4) write the domain row and outbox/job rows; (5) persist the response representation and commit. A crash/constraint failure rolls all these writes back. Unique constraints, not process-local maps, arbitrate concurrent duplicate keys. Treat canonicalization and response serialization as versioned contracts.

Do not retain raw bearer tokens or secrets in rows, logs, outbox payloads, or queue data. Persist only minimum event/job identifiers and fields, cap payload size, redact error strings, and set an explicit deletion/retention policy. Idempotency expiry is not automatic deletion: run a separately authorized, bounded retention operation and account for audit/legal holds.

## Outbox relay and BullMQ job operations

The service transaction inserts `background_jobs` and `outbox_events` atomically. The outbox relay claims batches with `FOR UPDATE SKIP LOCKED`, a random lease token, and a short lease. It submits an allowlisted BullMQ job using the stable job UUID as BullMQ `jobId`; only after queue acceptance does it mark the outbox row published. If the process crashes after enqueue and before the database acknowledgement, lease recovery re-enqueues. Stable queue job IDs reduce duplicate submissions while retained, but do not replace consumer-side idempotency or the unique durable job row. Do not promise exactly-once execution.

The SQL relay snippet uses bounded leases and fencing tokens: ack/retry/dead-letter updates must match both `event_id` and current `lease_token`; a stale worker cannot acknowledge a reclaimed lease. Retry only transient failures with capped exponential backoff and jitter; classify permanent/poison events, redact/store a stable error code rather than exception text, and move exhausted relay events to a durable dead-letter state. Alert on oldest pending age, lease expiry/reclaim rate, attempt distribution, dead letters and publish lag. Run a replay tool as an audited, authorized operator action; replays retain event ID and idempotency behavior and never accept an arbitrary tenant selector from the UI.

Worker policy defaults (adjust only with measured workload/ADR): maximum 5 processing attempts, exponential backoff starting at 1 s and capped at 15 min with jitter; stable job ID and unique `(tenant_id, job_type, dedupe_key)` for deduplication; durable `dead_letter` status after exhaustion and explicit operator replay; 30 s renewable lease with fencing token and periodic heartbeat (lease duration must exceed normal heartbeat interval); cooperative cancellation via persisted `cancel_requested_at`, queue removal when still waiting/delayed, and `AbortSignal`/checkpoint checks in active jobs; job result/trace retention 7 days for completed jobs and 30 days for failures unless product policy requires less, then purge/redact through controlled retention jobs. BullMQ internal completed/failed records should be retained long enough for diagnosis and bounded by age/count; do not let automatic removal erase the only evidence before corresponding DB state is reconciled. Restrict queue dashboards/replay controls to operations roles.

Expose Prometheus/OpenTelemetry metrics and structured logs with request ID, job ID, tenant-safe pseudonymous correlation, queue, attempt, duration and final state. Never use tenant ID, user ID, idempotency key or job ID as an unbounded metrics label. Readiness checks DB and queue connectivity separately; liveness must not depend on queue availability. Apply per-tenant fairness/concurrency limits at the application layer; BullMQ queue-wide concurrency alone is not a tenant quota.

## Backup, restore, deployment, and verification

Backups must match recovery-point/recovery-time objectives: encrypted and access-controlled PostgreSQL logical backups are suitable for a bounded reference restore smoke test; production recovery may require managed snapshots plus WAL/PITR/continuous archiving. Keep backup credentials separate, encrypt in transit/at rest, retain off-site/immutable copies, monitor age and failures, and document key recovery. A successful backup command is not proof of recoverability. Schedule restores into isolated databases, verify migration history, tenant counts/checksums and critical invariants, measure restore time, then destroy only the isolated restore target.

Deployment order: provision roles and TLS/network policy; create/baseline reviewed database; apply migrations with a single migration job; deploy web and worker versions compatible with both schema generations; validate readiness and tenant RLS; start relay/workers with bounded concurrency; observe error/lag; only then enable writes. Use expand/contract for schema changes; rollback application code without reversing applied migrations. Roll forward using a new migration. Test graceful shutdown: stop taking work, finish/cancel within deadline, relinquish leases safely, then close pools.

Run offline checks from the skill root:

```bash
python3 references/backend/nestjs-production/scripts/validate_production_reference.py
python3 -m unittest discover -s references/backend/nestjs-production/tests -p 'test_*.py'
bash -n references/backend/nestjs-production/scripts/run_pg_integration.sh
bash -n references/backend/nestjs-production/scripts/backup_restore_smoke.sh
```

Run actual SQL integration only against an explicitly disposable, already migrated database (see script header and `tests/README.md`). That harness does not launch PostgreSQL or apply migrations. No PostgreSQL server was available or contacted in this environment. No DB instance, Docker service, deployment, backup restore, production-sized migration, concurrency test, load test, security assessment, recovery exercise, Nest adapter implementation, or BullMQ end-to-end integration is bundled as verified evidence. No BullMQ end-to-end integration was performed. The source demo remains non-production until these components are implemented, compiled, reviewed, tested against the target managed PostgreSQL/BullMQ versions, deployed, and operated to documented SLOs.

## Decision and limits

This reference adds migrations, a pool/transaction contract, relay claims/leases, job lifecycle policy, backup/restore and guarded test procedures. The new SQL and test files are executable scaffolding, not a drop-in replacement for the Nest repositories. No package dependency is installed or added to the 0.14 service. Verify current advisories, supported Node/PostgreSQL versions, BullMQ backend maturity, licenses, managed service features, and license terms at adoption time. The source notes and exact research limits are in [SOURCE-EVIDENCE.md](SOURCE-EVIDENCE.md).
