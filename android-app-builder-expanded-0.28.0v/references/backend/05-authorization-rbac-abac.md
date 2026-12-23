# 05 · Authorization: RBAC, ABAC and default deny

## Authentication answers "who"; authorization answers "may they do this, here, now"

A valid token is not permission. The API must decide, per request, whether this subject may perform
this action on this resource in this tenant. The safest default is **deny**, then grant explicitly.
Every endpoint should have a declared permission; an endpoint with no policy is a bug, not a public
endpoint. Public routes are marked deliberately (`@Public()`), not left unannotated.

The reference `PolicyGuard` now denies any non-public route without a `@RequirePermission` declaration
(`src/authz/policy.guard.ts`). That converts "forgot the decorator" from a silent data leak into a
visible 403 during tests.

## The three models, and when each fits

| Model | Question | Strength | Weakness | Typical use |
|---|---|---|---|---|
| RBAC | Does the subject have role R? | Simple, auditable | Role explosion; no per-resource context | Tenant admin, member, auditor, support |
| ABAC | Do attributes of subject/resource/environment satisfy a rule? | Fine-grained, context-aware | Harder to reason about and test | Owner-only edit, region lock, time window |
| ReBAC | Is there a relationship path between subject and resource? | Natural for sharing/hierarchies | Requires a relationship store/graph | Document sharing, org hierarchies, project membership |

Most SaaS products need **RBAC for coarse access plus ABAC for resource-level narrowing**. ReBAC is
worth it when sharing is a product feature (Google-Drive-style), not when a simple `owner_id` column
does the job.

## The reference policy engine

The implementation is intentionally small and readable (`src/authz/policy-engine.ts`):

```ts
const ROLE_PERMISSIONS = {
  'tenant-admin': new Set(['*']),
  member: new Set(['orders:read', 'orders:write']),
  auditor: new Set(['orders:read']),
  'billing-admin': new Set(['billing:read', 'billing:write']),
};

can(principal, permission, resource?) {
  const granted = principal.roles.some(r => ROLE_PERMISSIONS[r]?.has('*') || ROLE_PERMISSIONS[r]?.has(permission));
  if (!granted) return { allowed: false, reason: 'role_missing' };

  if (resource?.tenantId && resource.tenantId !== principal.tenantId)
    return { allowed: false, reason: 'tenant_mismatch' };

  if (permission === 'orders:read' || permission === 'orders:write') {
    if (!resource) return { allowed: true, reason: 'role_grant' };
    if (resource.ownerId === principal.sub) return { allowed: true, reason: 'owner' };
    if (principal.roles.includes('tenant-admin') || principal.roles.includes('auditor'))
      return { allowed: true, reason: 'tenant_wide_role' };
    return { allowed: false, reason: 'not_owner' };
  }
  return { allowed: true, reason: 'role_grant' };
}
```

Design rules encoded here:

1. **Role grant first** — an attribute rule cannot widen a permission the role does not hold.
2. **Tenant check before ownership** — a resource from another tenant is never reachable, even if the
   caller somehow owns its ID.
3. **Resource check in the service** — the guard checks the coarse permission; the service loads the
   resource and calls `assert(principal, permission, resource)` before mutating it. A controller-only
   check is a TOCTOU bug waiting to happen.
4. **Explicit reasons** — `role_missing`, `tenant_mismatch`, `not_owner` are useful in tests and logs;
   the client only sees a generic `forbidden` with a trace ID.
5. **Deny unknown permissions** — no fallback `return true` for an unrecognized permission.

### Wiring

```ts
@RequirePermission('orders:read')
@Controller({ path: 'orders', version: '1' })
export class OrdersController {
  @Get(':id')
  get(@CurrentPrincipal() p: Principal, @Param('id') id: string) {
    return this.orders.get(p, id); // service checks ownership
  }

  @Delete(':id')
  @RequirePermission('orders:delete')
  remove(@CurrentPrincipal() p: Principal, @Param('id') id: string) {
    this.orders.delete(p, id); // tenant-admin only
  }
}
```

`PolicyGuard` runs after `JwtAuthGuard` and `TenantGuard`; it requires a principal. Tests cover
missing token, member vs admin, owner vs non-owner, cross-tenant ID and unknown permission
(`test/authz.e2e.spec.ts`, `test/policy-engine.spec.ts`).

## Roles: keep them few and meaningful

A workable starting set:

| Role | Scope | Can |
|---|---|---|
| `tenant-admin` | Tenant | Manage members, settings, billing, delete resources |
| `member` | Tenant | Read/write own resources, read shared tenant resources |
| `auditor` | Tenant | Read everything in the tenant, mutate nothing |
| `billing-admin` | Tenant | Read/write billing only |
| `platform-admin` | Platform | Cross-tenant operations, break-glass, audited |

Rules:

- Roles are **tenant-scoped**. The same user can be `member` in tenant A and `tenant-admin` in B.
- Do not encode tenant IDs in role names (`tenant-a-admin`); that is a role explosion and a migration
  problem. Store membership `(tenant_id, user_id, role)`.
- Separate platform administration from tenant administration. A platform admin should use a
  distinct client/audience and step-up authentication.
- Keep permissions as stable strings (`orders:read`) and map roles to permissions in code or a policy
  table. Do not scatter `if (role === 'admin')` checks across controllers.
- Role changes should be audited. If immediate effect matters, use short tokens and a server-side
  membership check for sensitive actions.

## Attributes that are safe to use

| Attribute | Source | Caveat |
|---|---|---|
| `sub` | Verified token | Stable, opaque; never email |
| `tenant_id` | Verified token, mapped from managed user attribute | Must be a string; reject arrays/objects |
| `roles` | Verified token or membership table | Token snapshot; may be stale |
| `owner_id` | Database row | Must be checked in the same transaction as the mutation |
| `status` | Database row | State transitions are domain rules, not just authz |
| `region` | Tenant/resource config | Do not trust a client header |
| `time` | Server clock | Use UTC; define business timezone explicitly |
| `mfa_level` | `acr`/`amr` claims | Require step-up for sensitive operations |
| `ip/device` | Request context | Weak signal; privacy-sensitive; never sole factor |

Do not use client-supplied headers (`X-User-Id`, `X-Role`, `X-Is-Admin`) as authorization inputs.
The only trusted sources are the verified token, the server-side session and the database.

## Keycloak authorization services

Keycloak's authorization services add resource servers, resources, scopes, policies and permissions
on top of OIDC. The 13 policy provider types are role, user, client, group, time, aggregate,
JavaScript, regex, resource, scope, UMA, client-scope. Use them when:

- You need centrally administered, fine-grained policies without redeploying the API.
- Multiple services share the same resource/permission model.
- UMA (User-Managed Access) sharing flows are a product requirement.

Do not use them when a small code-level policy table is enough; the admin plane, policy evaluation
and token overhead are real. If you do use them, the API still validates the token and checks the
permission decision; it does not trust a client-side "authorized" flag. The policy enforcement point
(PEP) belongs in your service, close to the resource.

Keycloak's JavaScript policy provider executes admin-defined scripts. Treat it as privileged code:
restrict who can edit policies, review scripts, and prefer declarative providers where possible.

## Supabase RLS as authorization

RLS is a powerful enforcement layer because it applies to every SQL path, including PostgREST and
realtime. The rules from Supabase's docs and the reference schema:

- Enable RLS and explicitly grant table privileges; RLS does not replace `GRANT`.
- One policy per operation (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) with `USING` and `WITH CHECK`.
- Use `auth.uid()` / a JWT claim function for the subject, and a tenant claim for isolation.
- Wrap stable helper functions in `select` so Postgres can cache the initPlan
  (`(select auth.uid()) = user_id`).
- Index the columns policies filter on (`tenant_id`, `owner_id`, `created_at`).
- Test through the real roles (`anon`, `authenticated`), not as the table owner. The table owner
  bypasses RLS unless `FORCE ROW LEVEL SECURITY` is set.
- Do not put joins in hot policies; use a security-definer helper with a fixed `search_path`.

The reference SQL (`assets/backend/reference-sql/schema.sql`) combines tenant, membership and owner
checks, forces RLS for the owner, and tests 11 scenarios including missing context, wrong tenant,
wrong owner, cross-tenant delete and index usage.

### RLS is not a complete authorization model

RLS filters rows; it does not express "only a tenant-admin may delete" unless the policy checks a
role claim or a membership role. It also does not protect non-SQL side effects, file storage or
external calls. Use RLS as defence in depth, with application-level policy for actions and resource
state.

## Appwrite permissions

Appwrite uses resource-level permissions with roles such as `any`, `users`, `user:<id>`,
`team:<teamId>/<role>` and project/team owner roles. It is simple and effective for document-style
resources. Limits to plan around:

- Team/project roles are coarse; complex ABAC needs application code or a custom function.
- Cross-collection relationships and joins are limited compared with SQL.
- Permission changes apply at the document level; bulk policy migration needs a scripted, audited
  job.

## Testing authorization

Build a **permission matrix** and test it like code:

| Subject | Resource | Action | Expected |
|---|---|---|---|
| member A | own order in A | read | 200 |
| member A | other's order in A | read | 403 |
| member A | order in B | read | 404 (invisible) |
| admin A | any order in A | delete | 204 |
| admin A | order in B | delete | 404/403 |
| auditor A | any order in A | write | 403 |
| no token | any | read | 401 |
| expired token | any | read | 401 |
| wrong audience | any | read | 401 |
| missing permission decorator | any | read | 403 |

Test at three levels: unit-test the policy engine with table-driven cases, e2e-test the HTTP boundary
with real tokens/fixtures, and integration-test the database policies with the real DB role. Do not
rely on one level; each catches different mistakes.

## Anti-patterns

| Anti-pattern | Consequence | Fix |
|---|---|---|
| `if (user.role === 'admin')` in every controller | Inconsistent checks, missed routes | Central policy + declared permissions |
| Trusting `X-Tenant-Id` | Cross-tenant access | Compare to verified claim, reject mismatch |
| Returning 403 for another tenant's resource | Leaks existence | Return 404 when existence is sensitive |
| Checking permission before loading the resource | TOCTOU, wrong owner | Load, then assert with resource attributes |
| Roles in the token only, no revocation | Stale privileges | Short tokens, server-side check for sensitive actions |
| RLS without `FORCE` | Table owner bypasses policies | `FORCE ROW LEVEL SECURITY` + test as app role |
| Wildcard CORS + credentials | Token theft from browsers | Exact origins, no wildcard with credentials |
| Client-side feature flags as security | Bypassable | Server enforces; flags are UX only |

Next: [06-multi-tenancy](06-multi-tenancy.md).
