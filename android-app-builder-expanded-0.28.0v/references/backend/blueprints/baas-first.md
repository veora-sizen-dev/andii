# Blueprint — BaaS-first (Supabase or Appwrite)

## When to use

- The product is mostly CRUD + auth + files + realtime + a few functions.
- The team is small and wants to ship an Android MVP quickly.
- SQL-first reporting/relations (Supabase) or unified document/storage/functions (Appwrite) matches the
  product.
- The expected scale and compliance fit a shared BaaS.

Avoid if domain workflows/authorization are complex, per-tenant physical isolation is required, or the
team cannot own the BaaS's query/RLS/upgrade model.

## Choose one

| Need | Supabase | Appwrite |
|---|---|---|
| Relational joins/reporting/window functions | Strong | Weak |
| Postgres extensions/vector/search | Strong | Limited |
| RLS as authorization | Strong | Different permission model |
| Unified auth/db/storage/functions console | Good | Strong |
| Document/collection model | Possible but awkward | Natural |
| Self-host simplicity | Many services | Single platform |
| Android SDK | `supabase-kt` (community) | Official Appwrite Android SDK |

Do not run both. If you need custom domain logic, put a NestJS service **in front of one** BaaS and
keep one identity owner; see the composition matrix.

## Supabase topology

```text
Android (supabase-kt, PKCE)
   │ HTTPS
   ▼
Envoy/API gateway ──▶ GoTrue (auth/JWT)
                  ├─▶ PostgREST (REST) ──▶ PostgreSQL (RLS)
                  ├─▶ Realtime (WAL → WebSocket, RLS on messages)
                  ├─▶ Storage API (S3, policies)
                  └─▶ Edge Functions (Deno, verify_jwt)
```

Rules:

- Keep the `service_role` key server-side only; Android uses the publishable/anon key + user JWT.
- Every table: RLS enabled, grants explicit, policies per operation, tenant/owner checks, indexes.
- Test policies through `anon`/`authenticated`, not as the table owner.
- Private realtime channels + RLS on `realtime.messages`.
- Edge Functions keep `verify_jwt` on unless a webhook has signature/replay protection.
- Pin Compose/service versions; upgrade the stack as a tested set.

## Appwrite topology

```text
Android (Appwrite SDK)
   │ HTTPS
   ▼
Appwrite API (REST/GraphQL/Realtime/S3)
   ├─ Auth (sessions/OAuth2/OIDC, PKCE)
   ├─ Databases (collections/documents, permissions)
   ├─ Storage (buckets/files, encryption)
   ├─ Functions (Open Runtimes, events/schedules)
   └─ Messaging/Realtime
```

Rules:

- Use teams/projects and resource permissions; avoid `any` for private data.
- Enable file encryption when the threat model requires it; plan key rotation.
- Functions: at-least-once, idempotency from event, secrets in platform store, bounded runtime.
- Pin server/SDK versions; read upgrade notes; test permissions after upgrades.
- Export data/files and keep an adapter layer around SDK calls for exit.

## Migration/exit

- Supabase: data is Postgres; move to NestJS+Postgres by replacing PostgREST/GoTrue calls, keeping RLS.
  Auth migration may require password resets; plan a dual-run.
- Appwrite: export collections/documents/files, re-model relations, replace permissions/URLs; budget
  for a rewrite of queries and realtime.
- Keep a `backend/` adapter interface in the Android app so the SDK is not leaked into UI/domain code.

## Production checklist

- [ ] One identity owner; no second IdP.
- [ ] RLS/permissions tested cross-tenant; service key never in app.
- [ ] Backups/PITR/export tested; storage lifecycle/quota.
- [ ] Rate limits/quotas at the edge and app level.
- [ ] Realtime private channels authorized; reconnect snapshot.
- [ ] Functions idempotent, bounded, secret-managed.
- [ ] Version pinning/upgrade plan; status page/degraded mode.
- [ ] Exit plan and data export format documented.
