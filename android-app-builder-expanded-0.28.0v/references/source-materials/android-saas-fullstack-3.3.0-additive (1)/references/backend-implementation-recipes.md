# Backend Implementation Recipes

These are concise, schematic patterns for adaptation. Pin dependency versions from current official docs, run integration tests against the selected deployment, and do not put server credentials in Android.

## A. NestJS REST service boundary

```ts
// Schematic; imports/versions depend on chosen Nest packages.
@Controller('v1/projects')
@UseGuards(AccessTokenGuard)
export class ProjectsController {
  constructor(private readonly projects: ProjectsService) {}

  @Get(':projectId')
  async getOne(@Param('projectId', ParseUUIDPipe) projectId: string,
               @CurrentPrincipal() principal: Principal) {
    return this.projects.getVisibleProject({
      projectId,
      principalId: principal.subject,
      tenantId: await this.projects.requireActiveTenant(principal.subject),
    });
  }
}

@Injectable()
export class ProjectsService {
  constructor(private readonly repo: ProjectRepository,
              private readonly policies: ProjectPolicy) {}
  async getVisibleProject(ctx: ProjectContext) {
    const project = await this.repo.findByIdAndTenant(ctx.projectId, ctx.tenantId);
    if (!project) throw new NotFoundException(); // avoid cross-tenant existence leak
    if (!await this.policies.canRead(ctx.principalId, ctx.tenantId, project)) {
      throw new ForbiddenException();
    }
    return project;
  }
}
```

Productionize with token issuer/audience/signature checks, global DTO validation + allowlists, explicit public-route metadata, OpenAPI contract, database parameterization, audit events, shared limiter store, request IDs and integration tests. A route guard is not enough: apply tenant filtering and object policy to every repository operation.

## B. Supabase/Postgres RLS tenant policy (schematic)

```sql
-- Model active membership in a protected relation; grant only what the app needs.
create table public.workspace_members (
  workspace_id uuid not null,
  user_id uuid not null references auth.users(id),
  role text not null check (role in ('owner','admin','member','viewer')),
  primary key (workspace_id, user_id)
);

create table public.documents (
  id uuid primary key default gen_random_uuid(),
  workspace_id uuid not null,
  title text not null,
  body text not null,
  created_by uuid not null references auth.users(id)
);

alter table public.workspace_members enable row level security;
alter table public.documents enable row level security;

create policy "members read documents" on public.documents
for select to authenticated
using (exists (
  select 1 from public.workspace_members m
  where m.workspace_id = documents.workspace_id
    and m.user_id = (select auth.uid())
));

create policy "editors insert documents" on public.documents
for insert to authenticated
with check (
  created_by = (select auth.uid()) and exists (
    select 1 from public.workspace_members m
    where m.workspace_id = documents.workspace_id
      and m.user_id = (select auth.uid()) and m.role in ('owner','admin','member')
  )
);
```

This illustrative fragment is intentionally incomplete: add update/delete policies using both `USING` and `WITH CHECK` as appropriate, protect membership administration from self-escalation, set grants narrowly, avoid recursive policy traps, index policy predicates, and test with real `anon`/`authenticated` JWT contexts. Never use a service-role key in the app; privileged server-side use must be isolated and narrowly scoped. For every tenant policy, test another tenant, unknown tenant, revoked membership, role change, and bulk query. See official Supabase RLS/secure-data references in `backend-repository-evidence.md`.

## C. Android → OIDC provider (Keycloak or compatible IdP)

1. Register a native/public client with exact redirect URIs; enable authorization code + PKCE (S256); keep client secret disabled/absent.
2. Start login using the system browser through a maintained native OIDC library; generate state, nonce and PKCE verifier/challenge; validate returned state/nonce.
3. Exchange code securely; backend accepts only access tokens for its configured issuer and audience. Verify signature, expiry, key rotation and required scopes/roles. Do not use an ID token as an API bearer token.
4. Resolve organization membership server-side (token organization claim can select context, but must not prove current authorization on its own). Enforce tenant filters in data layer.
5. Keep token/session lifecycle per selected library/provider guidance; redact tokens; exercise logout, revocation, refresh and account suspension.

Do not accept caller-selected issuer, redirect target, tenant or `kid` key URL. Reject wrong issuer, wrong audience, expired/not-yet-valid token, invalid signature, insufficient scope, suspended account and revoked membership.

## D. Private object storage with signed upload

```text
POST /v1/workspaces/{workspaceId}/uploads
  1. Validate access token + current membership + permission to create file.
  2. Validate declared size/type against policy; allocate opaque object key under server-selected tenant prefix.
  3. Return short-lived signed PUT URL constrained to method/key/content length/type where provider supports it.
Client uploads directly to private bucket.
POST /v1/workspaces/{workspaceId}/uploads/{uploadId}/complete
  4. Verify ownership/key/object existence/size; scan or quarantine if required; mark metadata ready idempotently.
GET /v1/workspaces/{workspaceId}/files/{fileId}/download
  5. Re-authorize membership and file access; return short-lived signed GET URL or stream content.
```

Never trust client-provided bucket, object path, ownership or MIME string as proof. Avoid durable public URLs for private files; revoke metadata/access on tenant removal and include storage access in audit trails.

## E. Rate limiting and reverse-proxy trust

- Classify routes: auth/reset/invite, read, write, search/export, webhook, upload, realtime connect/message.
- Key limits by user/tenant plus IP/device as appropriate; use shared storage for replicas and atomic increments; return consistent 429 + `Retry-After` without disclosing internal state.
- Apply concurrency/time/size limits separately; rate limiting alone does not prevent expensive work.
- Configure proxy trust to exact ingress/network ranges; never trust arbitrary forwarded IP headers from public clients.
- Fail safely if the limiter store is unavailable: define per-route fail-open/fail-closed behavior, alert on degraded enforcement, and test multi-instance consistency.
- Exempt or separately authenticate trusted webhooks; signature/replay/idempotency checks still required.

## F. Durable asynchronous work and realtime

For business events, commit the domain change and an outbox row atomically. A worker claims events with a lease/visibility timeout, processes idempotently using event ID, records attempt/result, retries bounded transient errors with jitter, and moves exhausted work to a reviewable dead-letter queue. Acknowledge only after durable state changes. Enforce tenant context when loading each event; never trust a queued tenant identifier without binding it to the persisted business record.

Publish realtime notifications from committed events after policy filtering. Authorize channel join and each sensitive action, minimize event payloads (often send only opaque record ID + version), and fetch current data through the normal authorized API. Test reconnect, revoked membership, duplicate/out-of-order events, cross-tenant topic guessing and replay.

## G. Validation checklist

- [ ] Wrong issuer/audience/signature/expiry rejected; no server secret in APK/AAB, resources, logs or crash reports.
- [ ] Authenticated user cannot enumerate or mutate another user's or tenant's records through REST, GraphQL, search, export or bulk APIs.
- [ ] Database grants/RLS and application service checks both tested; tenant reassignment blocked.
- [ ] Private objects, signed URL expiry and revoked-membership behavior tested.
- [ ] Rate limiting works across replicas; trusted proxy spoofing rejected; expensive endpoints have concurrency/time bounds.
- [ ] Webhook signatures, replay window, duplicate deliveries and idempotent processing tested.
- [ ] Queue retries/dead-letter/recovery and realtime subscription revocation tested.
- [ ] Migration, backup restore, operational alert, dependency update and incident runbooks reviewed.
