# 06 · Multi-tenancy: one token, one tenant, one query path

## Tenant models

| Model | Isolation | Cost | Best fit | Avoid when |
|---|---|---|---|---|
| Shared database, shared schema (`tenant_id`) | Logical, enforced by code + RLS | Lowest | Most SaaS, thousands of small tenants | Regulated data requiring physical separation |
| Shared database, schema per tenant | Stronger logical, per-tenant migrations | Medium | Mid-size B2B, per-tenant extensions | Thousands of tenants (schema/catalog bloat) |
| Database per tenant | Strongest logical/physical | High | Enterprise, compliance, noisy neighbors | Self-serve thousands of tenants with small DBs |
| Instance per tenant | Full isolation | Highest | Regulated/on-prem customers | Consumer scale |

Start with shared schema + `tenant_id` + RLS unless a contract or regulation requires more. Design the
data model so a future move to schema/database-per-tenant is possible: every tenant-owned table has
`tenant_id`, every unique key includes it, and no cross-tenant foreign key exists.

## The tenant resolution contract

The only trusted tenant source is the **verified token claim** (`tenant_id`). A header, subdomain or
path segment is a routing hint. The rule is:

1. Require the tenant claim on every non-public request.
2. If a routing hint is present, it must equal the claim; otherwise `403 tenant_mismatch`.
3. Never fall back to a default tenant when the claim is missing.
4. Validate the tenant ID format before using it in a query or cache key.
5. Bind the tenant to the request context for the entire async call chain.

The reference implementation:

```ts
const header = request.header('x-tenant-id')?.trim();
if (!header) throw new ProblemError(400, 'tenant_required', ...);
if (!TENANT_ID_PATTERN.test(header)) throw new ProblemError(400, 'tenant_invalid', ...);
if (request.principal.tenantId !== header)
  throw new ProblemError(403, 'tenant_mismatch', ...);
request.tenantId = header;
```

`TENANT_ID_PATTERN` is `^[a-z0-9][a-z0-9-]{2,62}$`; it prevents path traversal, SQL comment tricks
and Unicode confusables before the value reaches a query. The pattern is a contract, not a substitute
for parameterized queries.

### Propagating context safely

Do **not** store the tenant in a module-level variable, a singleton field or a default argument. Under
concurrency, one request will overwrite another. Use `AsyncLocalStorage` and run the handler inside
`defer` so the context survives the Observable subscription:

```ts
intercept(context, next) {
  const tenantId = context.switchToHttp().getRequest().tenantId;
  return defer(() => this.tenants.run({ tenantId }, () => next.handle()));
}
```

The repository calls `tenantContext.require()` and includes `tenant_id` in every `WHERE` and `INSERT`.
A missing context throws instead of returning the previous tenant's data. This is fail-closed by
construction. The reference tests assert that a missing tenant context cannot read or write.

For background jobs, do not inherit the request context. Pass the tenant explicitly in the job
payload and re-establish a context at the start of the worker; validate the tenant still exists and is
active.

## Database enforcement

### Shared schema with RLS

The minimum viable pattern (full schema in `assets/backend/reference-sql/schema.sql`):

```sql
ALTER TABLE app.orders ENABLE ROW LEVEL SECURITY;
ALTER TABLE app.orders FORCE ROW LEVEL SECURITY;

CREATE POLICY orders_select ON app.orders
  FOR SELECT TO saas_app
  USING (tenant_id = app.current_tenant() AND app.is_member(tenant_id));

CREATE POLICY orders_insert ON app.orders
  FOR INSERT TO saas_app
  WITH CHECK (
    tenant_id = app.current_tenant()
    AND owner_id = app.current_user()
    AND app.is_member(tenant_id)
  );
```

Set the context per transaction:

```sql
BEGIN;
SELECT set_config('app.tenant_id', 'tenant-a', true);
SELECT set_config('app.user_id', 'user-1', true);
-- queries
COMMIT;
```

Why `FORCE` matters: a table owner bypasses RLS by default. Tests must connect as an unprivileged
application role, not as the owner/superuser, or they prove nothing. The reference suite connects as
`saas_app` and covers 11 cases, including missing context, wrong tenant, wrong owner, cross-tenant
delete and index usage.

RLS performance rules (from Supabase's docs, verified in the reference schema):

- Index `(tenant_id, owner_id, created_at)` for tenant-scoped lists.
- Wrap stable functions in `select` to allow initPlan caching.
- Avoid joins in hot policies; use a security-definer membership helper with `search_path` pinned.
- Keep policies simple enough to read; complex policy logic belongs in a tested function.

### Schema/database per tenant

Use a tenant registry that maps `tenant_id` → schema/database/connection. The application resolves the
connection after verifying the claim. Risks:

- Connection-pool explosion; use a pool per database with a hard cap.
- Migration fan-out; run migrations in a controlled job with progress and rollback.
- Cross-tenant reporting; use a separate analytics store/ETL, not ad-hoc joins across databases.
- Tenant deletion/export; make it a first-class workflow with audit and retention rules.

Never let a client choose the schema/database name directly. Map an opaque tenant ID through a
server-side registry.

## Tenant lifecycle

| Stage | Operations | Controls |
|---|---|---|
| Create | Insert tenant, owner membership, defaults, namespace | Idempotent request; unique slug; audit |
| Invite | Create invitation with expiry and single-use token | Email verification; role assignment; rate limit |
| Suspend | Block writes, keep reads/export | Reason, actor, timestamp; notify owners |
| Reactivate | Restore writes after review | Re-check entitlements and seats |
| Export | Produce portable archive | Async job, signed URL, expiry, audit |
| Delete | Soft delete, grace period, hard delete | Legal hold, backups retention, confirmation |

Tenant IDs should be opaque (UUID/ULID) or validated slugs. Do not use sequential integers as public
tenant identifiers; they invite enumeration and make migrations harder.

## Membership and invitations

Membership is the join between user and tenant with a role:

```sql
CREATE TABLE app.memberships (
  tenant_id text NOT NULL REFERENCES app.tenants(id),
  user_id   text NOT NULL,
  role      text NOT NULL CHECK (role IN ('tenant-admin','member','auditor')),
  PRIMARY KEY (tenant_id, user_id)
);
```

Rules:

- A user can belong to many tenants; the token carries the **active** tenant. Switching tenants
  requires a new token or a token-exchange flow, not a header change.
- Invitations are single-use, expiring, hashed at rest, and bound to the invited email/subject.
- Removing a member revokes sessions/tokens for that tenant; short access tokens limit the window.
- The last tenant-admin cannot be removed without transferring ownership.
- Audit membership changes; they are privilege changes.

## Noisy neighbors

Shared infrastructure means one tenant can degrade another. Controls:

- Per-tenant rate limits and concurrency caps (see [10](10-rate-limits-resilience.md)).
- Query timeouts and statement timeouts per role.
- Per-tenant storage quotas and function invocation limits.
- Queue fairness: per-tenant partitions or weighted queues; avoid one global FIFO.
- Cache keys include tenant ID; never share a cache entry across tenants.
- Metrics/logs include a tenant hash, not raw PII, and support per-tenant dashboards.

## Tenant isolation test suite

At minimum:

1. Tenant A cannot read tenant B rows through any endpoint.
2. Tenant A cannot read tenant B rows by guessing IDs (expect 404, not 403, when existence is
   sensitive).
3. Tenant A cannot insert a row with tenant B's ID.
4. Tenant A cannot update a row to tenant B.
5. Tenant A cannot delete tenant B rows.
6. A token with no tenant claim is rejected.
7. A header that differs from the claim is rejected.
8. A background job without explicit tenant context fails closed.
9. RLS is enabled and forced; the app role is not the owner/superuser.
10. Cache keys and rate-limit keys include the tenant.

The reference tests cover 1–5 and 7–9 at the SQL/API layers; the Nest e2e tests cover 6–7 and the
policy engine covers ownership. Add a fuzz/property test for tenant ID formats if you accept
user-supplied slugs.

## Anti-patterns

| Anti-pattern | Failure | Fix |
|---|---|---|
| `WHERE tenant_id = ?` in some queries only | One missed query leaks data | Tenant-scoped repository + RLS |
| Tenant in a global variable | Cross-request contamination | AsyncLocalStorage/request scope |
| Header-only tenancy | Anyone can switch tenants | Compare to verified claim |
| `tenant_id` nullable | Rows with no owner become invisible or shared | `NOT NULL`, backfill, constraint |
| Cross-tenant foreign keys | Referential leaks and orphan data | Composite keys including tenant |
| Shared cache without tenant key | Data leak | Prefix every key with tenant |
| Realm-per-tenant for every free signup | Admin/DB overhead | Shared realm + organizations/groups; silo only for enterprise |

Next: [07-realtime-events](07-realtime-events.md).
