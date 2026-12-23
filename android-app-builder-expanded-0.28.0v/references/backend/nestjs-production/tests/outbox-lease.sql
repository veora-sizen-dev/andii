-- Run only with saas_outbox_worker against a disposable *_test DB.
-- The producer fixture commits exactly one job/outbox pair and rolls back a
-- second pair; check both facts through the relay-only RLS policy.
DO $$
DECLARE
  n integer;
BEGIN
  SELECT count(*) INTO n FROM app.outbox_events
   WHERE event_type = 'job.requested'
     AND job_id = '15000000-0000-4000-8000-000000000010';
  IF n <> 1 THEN RAISE EXCEPTION 'expected one committed job event, got %', n; END IF;
  SELECT count(*) INTO n FROM app.outbox_events
   WHERE job_id = '15000000-0000-4000-8000-000000000011';
  IF n <> 0 THEN RAISE EXCEPTION 'rolled-back outbox event survived'; END IF;

  UPDATE app.outbox_events
     SET attempts = attempts + 1, lease_owner = 'fixture-worker-a',
         lease_token = '15000000-0000-4000-8000-000000000020',
         lease_until = clock_timestamp() + interval '30 seconds'
   WHERE job_id = '15000000-0000-4000-8000-000000000010'
     AND published_at IS NULL AND dead_lettered_at IS NULL;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 1 THEN RAISE EXCEPTION 'expected exactly one first lease, got %', n; END IF;

  -- Simulate process loss and expiry, then reclaim with a fresh fencing token.
  UPDATE app.outbox_events
     SET lease_until = clock_timestamp() - interval '1 second'
   WHERE job_id = '15000000-0000-4000-8000-000000000010'
     AND lease_token = '15000000-0000-4000-8000-000000000020';
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 1 THEN RAISE EXCEPTION 'could not expire first lease'; END IF;

  UPDATE app.outbox_events
     SET attempts = attempts + 1, lease_owner = 'fixture-worker-b',
         lease_token = '15000000-0000-4000-8000-000000000021',
         lease_until = clock_timestamp() + interval '30 seconds'
   WHERE job_id = '15000000-0000-4000-8000-000000000010'
     AND lease_until < clock_timestamp()
     AND published_at IS NULL AND dead_lettered_at IS NULL;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 1 THEN RAISE EXCEPTION 'expected one reclaimed lease, got %', n; END IF;

  -- A stale worker's acknowledgement is fenced by the current lease token.
  UPDATE app.outbox_events
     SET published_at = clock_timestamp(), lease_owner = NULL,
         lease_token = NULL, lease_until = NULL
   WHERE job_id = '15000000-0000-4000-8000-000000000010'
     AND lease_token = '15000000-0000-4000-8000-000000000020';
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n <> 0 THEN RAISE EXCEPTION 'stale lease token acknowledged an event'; END IF;
END $$;
