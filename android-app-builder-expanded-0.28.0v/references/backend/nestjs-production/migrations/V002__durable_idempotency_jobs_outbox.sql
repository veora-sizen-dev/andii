-- Requires the reviewed V001 RLS baseline or a reviewed Flyway baseline at v1.
-- Role provisioning is external; all runtime roles are non-owner and non-BYPASSRLS.

CREATE TABLE app.idempotency_records (
  tenant_id text NOT NULL REFERENCES app.tenants(id) ON DELETE CASCADE,
  actor_id text NOT NULL,
  route_key text NOT NULL,
  idempotency_key text NOT NULL,
  request_sha256 bytea NOT NULL CHECK (octet_length(request_sha256) = 32),
  state text NOT NULL CHECK (state IN ('in_progress', 'completed')),
  response_status smallint,
  response_body jsonb,
  created_at timestamptz NOT NULL DEFAULT now(),
  expires_at timestamptz NOT NULL,
  PRIMARY KEY (tenant_id, actor_id, route_key, idempotency_key),
  CHECK ((state = 'completed') = (response_status IS NOT NULL)),
  CHECK ((state = 'completed') = (response_body IS NOT NULL)),
  CHECK (response_status IS NULL OR response_status BETWEEN 100 AND 599)
);
CREATE INDEX idempotency_expiry_idx ON app.idempotency_records (expires_at);
ALTER TABLE app.idempotency_records ENABLE ROW LEVEL SECURITY;
ALTER TABLE app.idempotency_records FORCE ROW LEVEL SECURITY;
CREATE POLICY idempotency_tenant_scope ON app.idempotency_records
  FOR ALL TO saas_app
  USING (tenant_id = app.current_tenant()
         AND actor_id = app.current_user()
         AND app.is_member(tenant_id))
  WITH CHECK (tenant_id = app.current_tenant()
              AND actor_id = app.current_user()
              AND app.is_member(tenant_id));
ALTER TABLE app.idempotency_records OWNER TO saas_schema_owner;
GRANT SELECT, INSERT ON app.idempotency_records TO saas_app;
GRANT UPDATE (state, response_status, response_body, expires_at)
  ON app.idempotency_records TO saas_app;

CREATE TABLE app.background_jobs (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id text NOT NULL REFERENCES app.tenants(id) ON DELETE CASCADE,
  requested_by text NOT NULL,
  job_type text NOT NULL,
  dedupe_key text NOT NULL,
  payload jsonb NOT NULL,
  status text NOT NULL DEFAULT 'queued'
    CHECK (status IN ('queued', 'running', 'succeeded', 'failed', 'dead_letter', 'cancelled')),
  attempt_count smallint NOT NULL DEFAULT 0 CHECK (attempt_count >= 0),
  max_attempts smallint NOT NULL DEFAULT 5 CHECK (max_attempts BETWEEN 1 AND 10),
  available_at timestamptz NOT NULL DEFAULT now(),
  lease_owner text,
  lease_token uuid,
  lease_until timestamptz,
  cancel_requested_at timestamptz,
  completed_at timestamptz,
  last_error_code text,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (tenant_id, job_type, dedupe_key),
  UNIQUE (tenant_id, id),
  CHECK (attempt_count <= max_attempts),
  CHECK ((lease_token IS NULL) = (lease_until IS NULL)),
  CHECK ((lease_token IS NULL) = (lease_owner IS NULL)),
  CHECK ((status = 'running') = (lease_token IS NOT NULL)),
  CHECK (status <> 'cancelled' OR cancel_requested_at IS NOT NULL),
  CHECK ((status IN ('succeeded', 'failed', 'dead_letter', 'cancelled')) = (completed_at IS NOT NULL)),
  CHECK (pg_column_size(payload) <= 65536)
);
CREATE INDEX background_jobs_ready_idx
  ON app.background_jobs (available_at, created_at, id)
  WHERE status IN ('queued', 'running');
CREATE INDEX background_jobs_tenant_status_idx
  ON app.background_jobs (tenant_id, status, created_at DESC);
ALTER TABLE app.background_jobs ENABLE ROW LEVEL SECURITY;
ALTER TABLE app.background_jobs FORCE ROW LEVEL SECURITY;
CREATE POLICY background_jobs_app_select ON app.background_jobs
  FOR SELECT TO saas_app
  USING (tenant_id = app.current_tenant()
         AND requested_by = app.current_user()
         AND app.is_member(tenant_id));
CREATE POLICY background_jobs_app_insert ON app.background_jobs
  FOR INSERT TO saas_app
  WITH CHECK (tenant_id = app.current_tenant()
              AND requested_by = app.current_user()
              AND app.is_member(tenant_id));
CREATE POLICY background_jobs_app_cancel ON app.background_jobs
  FOR UPDATE TO saas_app
  USING (tenant_id = app.current_tenant()
         AND requested_by = app.current_user()
         AND app.is_member(tenant_id)
         AND status IN ('queued', 'running'))
  WITH CHECK (tenant_id = app.current_tenant()
              AND requested_by = app.current_user()
              AND app.is_member(tenant_id)
              AND status IN ('queued', 'running'));
-- The worker sees only this control table across tenants. Keep payload to bounded,
-- non-secret references; business reads must use a separate saas_app transaction
-- with tenant_id/requested_by loaded from this trusted persisted row.
CREATE POLICY background_jobs_worker ON app.background_jobs
  FOR ALL TO saas_job_worker USING (true) WITH CHECK (true);
ALTER TABLE app.background_jobs OWNER TO saas_schema_owner;
GRANT SELECT, INSERT ON app.background_jobs TO saas_app;
GRANT UPDATE (cancel_requested_at, updated_at)
  ON app.background_jobs TO saas_app;
GRANT SELECT ON app.background_jobs TO saas_job_worker;
GRANT UPDATE (status, attempt_count, available_at, lease_owner, lease_token,
              lease_until, cancel_requested_at, completed_at, last_error_code, updated_at)
  ON app.background_jobs TO saas_job_worker;

CREATE TABLE app.outbox_events (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id text NOT NULL REFERENCES app.tenants(id) ON DELETE CASCADE,
  event_type text NOT NULL,
  job_id uuid,
  aggregate_type text,
  aggregate_id text,
  payload jsonb NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  available_at timestamptz NOT NULL DEFAULT now(),
  attempts smallint NOT NULL DEFAULT 0 CHECK (attempts BETWEEN 0 AND 12),
  lease_owner text,
  lease_token uuid,
  lease_until timestamptz,
  published_at timestamptz,
  dead_lettered_at timestamptz,
  last_error_code text,
  CHECK ((lease_token IS NULL) = (lease_until IS NULL)),
  CHECK ((lease_token IS NULL) = (lease_owner IS NULL)),
  CHECK (published_at IS NULL OR dead_lettered_at IS NULL),
  CHECK (pg_column_size(payload) <= 65536),
  CHECK (event_type <> 'job.requested' OR job_id IS NOT NULL)
);
ALTER TABLE app.outbox_events
  ADD CONSTRAINT outbox_job_tenant_fk
  FOREIGN KEY (tenant_id, job_id)
  REFERENCES app.background_jobs (tenant_id, id) ON DELETE CASCADE;
CREATE UNIQUE INDEX outbox_one_job_request_idx
  ON app.outbox_events (job_id) WHERE event_type = 'job.requested';
CREATE INDEX outbox_ready_idx
  ON app.outbox_events (available_at, created_at, id)
  WHERE published_at IS NULL AND dead_lettered_at IS NULL;
ALTER TABLE app.outbox_events ENABLE ROW LEVEL SECURITY;
ALTER TABLE app.outbox_events FORCE ROW LEVEL SECURITY;
CREATE POLICY outbox_app_insert ON app.outbox_events
  FOR INSERT TO saas_app
  WITH CHECK (tenant_id = app.current_tenant() AND app.is_member(tenant_id));
-- Relay role receives cross-tenant visibility for this narrow table only; payload
-- minimization is mandatory. It is not granted business-table access or BYPASSRLS.
CREATE POLICY outbox_relay_access ON app.outbox_events
  FOR ALL TO saas_outbox_worker USING (true) WITH CHECK (true);
ALTER TABLE app.outbox_events OWNER TO saas_schema_owner;
GRANT INSERT ON app.outbox_events TO saas_app;
GRANT SELECT ON app.outbox_events TO saas_outbox_worker;
GRANT UPDATE (attempts, available_at, lease_owner, lease_token, lease_until,
              published_at, dead_lettered_at, last_error_code)
  ON app.outbox_events TO saas_outbox_worker;
GRANT USAGE ON SCHEMA app TO saas_outbox_worker, saas_job_worker;
