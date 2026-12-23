-- Run only with saas_app against a disposable *_test DB; synthetic rows only.
BEGIN;
SELECT set_config('app.tenant_id', 'skill15-tenant-a', true);
SELECT set_config('app.user_id', 'skill15-user-a', true);
INSERT INTO app.background_jobs
  (id, tenant_id, requested_by, job_type, dedupe_key, payload)
VALUES
  ('15000000-0000-4000-8000-000000000011', 'skill15-tenant-a', 'skill15-user-a',
   'fixture.noop', 'rolled-back', '{"fixture":"rollback"}'::jsonb);
INSERT INTO app.outbox_events
  (id, tenant_id, event_type, job_id, payload)
VALUES
  ('15000000-0000-4000-8000-000000000031', 'skill15-tenant-a', 'job.requested',
   '15000000-0000-4000-8000-000000000011',
   '{"jobId":"15000000-0000-4000-8000-000000000011"}'::jsonb);
ROLLBACK;

BEGIN;
SELECT set_config('app.tenant_id', 'skill15-tenant-a', true);
SELECT set_config('app.user_id', 'skill15-user-a', true);
INSERT INTO app.background_jobs
  (id, tenant_id, requested_by, job_type, dedupe_key, payload)
VALUES
  ('15000000-0000-4000-8000-000000000010', 'skill15-tenant-a', 'skill15-user-a',
   'fixture.noop', 'committed', '{"fixture":"committed"}'::jsonb);
INSERT INTO app.outbox_events
  (id, tenant_id, event_type, job_id, payload)
VALUES
  ('15000000-0000-4000-8000-000000000030', 'skill15-tenant-a', 'job.requested',
   '15000000-0000-4000-8000-000000000010',
   '{"jobId":"15000000-0000-4000-8000-000000000010"}'::jsonb);
COMMIT;

-- Duplicate tenant/job_type/dedupe_key is rejected at the durable authority.
BEGIN;
SELECT set_config('app.tenant_id', 'skill15-tenant-a', true);
SELECT set_config('app.user_id', 'skill15-user-a', true);
DO $$
BEGIN
  BEGIN
    INSERT INTO app.background_jobs
      (tenant_id, requested_by, job_type, dedupe_key, payload)
    VALUES
      ('skill15-tenant-a', 'skill15-user-a', 'fixture.noop', 'committed', '{}'::jsonb);
    RAISE EXCEPTION 'duplicate job dedupe key unexpectedly inserted';
  EXCEPTION WHEN unique_violation THEN NULL;
  END;
END $$;
ROLLBACK;
