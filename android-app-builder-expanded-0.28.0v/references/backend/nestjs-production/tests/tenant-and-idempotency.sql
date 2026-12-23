-- Run only with the non-owner saas_app role against a disposable *_test DB.
BEGIN;
SELECT set_config('app.tenant_id', 'skill15-tenant-a', true);
SELECT set_config('app.user_id', 'skill15-user-a', true);
DO $$
DECLARE n integer;
BEGIN
  SELECT count(*) INTO n FROM app.orders;
  IF n <> 1 THEN RAISE EXCEPTION 'tenant A expected one visible order, got %', n; END IF;
  IF EXISTS (SELECT 1 FROM app.orders WHERE id = '15000000-0000-4000-8000-000000000002') THEN
    RAISE EXCEPTION 'tenant A saw tenant B order';
  END IF;
  UPDATE app.orders SET amount_cents = amount_cents + 1
   WHERE id = '15000000-0000-4000-8000-000000000002';
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 0 THEN RAISE EXCEPTION 'cross-tenant update unexpectedly affected % rows', n; END IF;
  BEGIN
    INSERT INTO app.orders (tenant_id, owner_id, currency, amount_cents)
    VALUES ('skill15-tenant-b', 'skill15-user-a', 'USD', 500);
    RAISE EXCEPTION 'cross-tenant insert unexpectedly succeeded';
  EXCEPTION WHEN insufficient_privilege THEN
    NULL; -- Expected RLS denial.
  END;
END $$;

-- Missing/empty context is default-deny. The role remains the same and setting
-- is transaction-local; no pooled session setting is assumed.
SELECT set_config('app.tenant_id', '', true);
SELECT set_config('app.user_id', '', true);
DO $$
DECLARE n integer;
BEGIN
  SELECT count(*) INTO n FROM app.orders;
  IF n <> 0 THEN RAISE EXCEPTION 'missing context exposed % rows', n; END IF;
END $$;
ROLLBACK;

BEGIN;
SELECT set_config('app.tenant_id', 'skill15-tenant-a', true);
SELECT set_config('app.user_id', 'skill15-user-a', true);
INSERT INTO app.idempotency_records
  (tenant_id, actor_id, route_key, idempotency_key, request_sha256, state,
   response_status, response_body, expires_at)
VALUES
  ('skill15-tenant-a', 'skill15-user-a', 'POST /v1/orders', 'skill15-idem-key',
   decode(repeat('a1', 32), 'hex'), 'completed', 201, '{"fixture":true}'::jsonb,
   now() + interval '1 day');
DO $$
BEGIN
  BEGIN
    INSERT INTO app.idempotency_records
      (tenant_id, actor_id, route_key, idempotency_key, request_sha256, state,
       response_status, response_body, expires_at)
    VALUES
      ('skill15-tenant-a', 'skill15-user-a', 'POST /v1/orders', 'skill15-idem-key',
       decode(repeat('b2', 32), 'hex'), 'completed', 201, '{"fixture":false}'::jsonb,
       now() + interval '1 day');
    RAISE EXCEPTION 'duplicate idempotency key unexpectedly inserted';
  EXCEPTION WHEN unique_violation THEN
    NULL; -- Adapter must then compare digest and return 409 for changed payload.
  END;
END $$;
ROLLBACK;
