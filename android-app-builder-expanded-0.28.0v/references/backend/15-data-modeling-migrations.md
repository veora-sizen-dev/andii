# 15 · Data modelling and migrations

## Model for the tenant from day one

Every tenant-owned table gets:

```sql
CREATE TABLE app.orders (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id     text NOT NULL REFERENCES app.tenants(id),
  owner_id      text NOT NULL,
  status        text NOT NULL DEFAULT 'pending'
                CHECK (status IN ('pending','paid','cancelled')),
  currency      char(3) NOT NULL,
  amount_cents  integer NOT NULL CHECK (amount_cents >= 0),
  created_at    timestamptz NOT NULL DEFAULT now(),
  updated_at    timestamptz NOT NULL DEFAULT now(),
  version       integer NOT NULL DEFAULT 1
);
```

Rules:

- `tenant_id` is `NOT NULL` and part of every tenant-scoped unique key/index.
- Foreign keys that cross tenants are forbidden; use composite keys
  `(tenant_id, id)` if a child references a parent.
- Use `timestamptz` (UTC), not `timestamp` without zone. Store the business timezone separately if
  reports need it.
- Money is integer minor units + ISO 4217 currency; never `float`/`double`.
- Status is a constrained string/enum with an explicit transition table in code.
- Add `version` for optimistic concurrency; increment on update and compare in the `WHERE`.
- Soft delete (`deleted_at`) only when restore/audit requires it; otherwise hard delete with an audit
  record. Soft-deleted rows need partial indexes and policies.

## Indexes that match the access path

The reference schema uses:

```sql
CREATE INDEX orders_tenant_owner_created_idx
  ON app.orders (tenant_id, owner_id, created_at DESC);
```

General rules:

- Lead with `tenant_id` for tenant-scoped queries; the planner can use the rest of the index.
- Match the `ORDER BY` direction/columns for pagination.
- Use partial indexes for hot subsets (`WHERE status = 'pending'`).
- Use GIN/trigram for search, but bound the query and avoid leading wildcards on large tables.
- Create indexes concurrently in production; monitor `pg_stat_progress_create_index`.
- Every index costs writes/storage; remove unused ones based on `pg_stat_user_indexes`.

## Outbox table

```sql
CREATE TABLE app.outbox (
  id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id      text NOT NULL,
  event_type     text NOT NULL,
  aggregate_id   text NOT NULL,
  payload        jsonb NOT NULL,
  schema_version integer NOT NULL DEFAULT 1,
  created_at     timestamptz NOT NULL DEFAULT now(),
  published_at   timestamptz,
  attempts       integer NOT NULL DEFAULT 0,
  last_error     text,
  dead_lettered_at timestamptz
);

CREATE INDEX outbox_unpublished_idx
  ON app.outbox (created_at)
  WHERE published_at IS NULL AND dead_lettered_at IS NULL;
```

The relay claims a batch with `FOR UPDATE SKIP LOCKED`, publishes, marks published or failed. Keep
the payload immutable; if the event schema changes, write a new version. Archive/partition old rows
to keep the index small.

## Idempotency table

```sql
CREATE TABLE app.idempotency_keys (
  tenant_id   text NOT NULL,
  subject_id  text NOT NULL,
  route       text NOT NULL,
  key         text NOT NULL,
  request_hash text NOT NULL,
  status      text NOT NULL CHECK (status IN ('in_progress','completed')),
  response_status integer,
  response_body jsonb,
  created_at  timestamptz NOT NULL DEFAULT now(),
  expires_at  timestamptz NOT NULL,
  PRIMARY KEY (tenant_id, subject_id, route, key)
);
```

Use a unique constraint/atomic insert to dedupe concurrent requests. Store the response only after
the transaction commits; an in-progress row blocks/returns 409/waits. Clean up expired rows with a
scheduled job; do not let the table grow forever.

## Migration workflow

Use a migration tool (Flyway, Liquibase, Prisma Migrate, Drizzle, Knex, Alembic) with:

- Versioned, immutable migration files committed to the repo.
- A schema history table; never edit an applied migration.
- Separate migration and runtime credentials; runtime cannot DDL.
- A preflight check for locks/long transactions; run during low traffic.
- Backups/PITR before destructive changes.
- A rollback plan: forward-fix preferred; restore only with data-loss awareness.

### Expand/contract example: rename `name` → `display_name`

1. Add nullable `display_name`.
2. Deploy code writing both, reading `name` with fallback.
3. Backfill in batches (`WHERE display_name IS NULL LIMIT 1000`), throttle.
4. Add constraint/not-null after backfill.
5. Switch reads to `display_name`; keep writing both for one release.
6. Stop writing `name`; drop it after the compatibility window.

Never `ALTER TABLE ... RENAME COLUMN` in a live system with old code; old queries break instantly.

## Large tables and partitioning

- Partition by time (`created_at` monthly) for append-only events/logs; partition by tenant hash for
  very large multi-tenant tables if queries always filter tenant.
- Partitioning adds complexity: global unique constraints need the partition key, cross-partition
  queries are slower, and migrations must handle every partition.
- Archive cold partitions to cheaper storage; keep the hot partition small.
- Do not partition a table that fits comfortably in memory/index; measure first.

## JSONB: use sparingly

JSONB is useful for flexible metadata, provider payloads and audit details. It is not a substitute
for a schema:

- Keep tenant ID, status, owner, timestamps and anything you query/filter as columns.
- Add GIN indexes only for the operators you use; JSONB indexes are large.
- Validate JSON shape at the application boundary; a schema-less column becomes a data swamp.
- Avoid storing secrets/PII in JSONB; it is easy to leak in logs/exports.

## Data lifecycle

| Stage | Implementation |
|---|---|
| Create | Defaults, tenant/owner, audit |
| Update | Optimistic version, `updated_at`, audit |
| Soft delete | `deleted_at`, partial indexes/policies, restore path |
| Hard delete | Cascade/transaction, object storage cleanup, audit |
| Export | Async job, signed URL, expiry, tenant filter |
| Archive | Move cold rows to archive tables/object storage |
| Retention | Scheduled deletion/anonymization per policy |

Tenant deletion is a workflow, not a `DELETE FROM tenants CASCADE` in a controller. It needs
confirmation, grace period, legal-hold check, async job, progress/errors, audit and backup retention
rules.

## Testing data changes

- Migration up/down on an empty DB and a production-size snapshot.
- Constraint tests: null tenant, duplicate key, negative money, invalid status.
- Index tests: `EXPLAIN` shows the expected index for hot queries.
- RLS tests: run as the app role, not the owner.
- Backfill tests: idempotent, resumable, no long locks.
- Data integrity: no orphan rows, no cross-tenant FKs, counts reconcile after migration.

Next: [16-specialist-workflows](16-specialist-workflows.md).
