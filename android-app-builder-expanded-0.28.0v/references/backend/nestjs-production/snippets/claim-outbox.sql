-- Parameterized SQL template. Bind $1 batch size, $2 worker ID, $3 lease seconds.
-- Run in a short transaction on the saas_outbox_worker role; do not include network I/O.
WITH candidates AS (
  SELECT id
    FROM app.outbox_events
   WHERE published_at IS NULL
     AND dead_lettered_at IS NULL
     AND available_at <= clock_timestamp()
     AND (lease_until IS NULL OR lease_until < clock_timestamp())
     AND attempts < 12
   ORDER BY available_at, created_at, id
   FOR UPDATE SKIP LOCKED
   LIMIT $1
), claimed AS (
  UPDATE app.outbox_events AS e
     SET attempts = e.attempts + 1,
         lease_owner = $2,
         lease_token = gen_random_uuid(),
         lease_until = clock_timestamp() + make_interval(secs => $3)
    FROM candidates AS c
   WHERE e.id = c.id
   RETURNING e.id, e.tenant_id, e.event_type, e.job_id, e.payload,
             e.attempts, e.lease_token, e.lease_until
)
SELECT * FROM claimed;

-- After queue.add({ jobId: job_id }) is accepted, ack only with this lease fence:
-- UPDATE app.outbox_events
--    SET published_at = clock_timestamp(), lease_owner = NULL,
--        lease_token = NULL, lease_until = NULL
--  WHERE id = $1 AND lease_token = $2
--    AND published_at IS NULL AND dead_lettered_at IS NULL;
-- Require rowCount = 1. A stale lease must not be treated as success.

-- On transient enqueue failure, update only where id + lease_token still match;
-- clear lease fields; set available_at with capped exponential backoff + jitter.
-- On the twelfth failed relay attempt, set dead_lettered_at instead. Store only a
-- stable redacted error code, never a raw exception or payload in logs.
