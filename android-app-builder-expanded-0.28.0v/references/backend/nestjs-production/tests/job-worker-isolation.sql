-- Run only as saas_job_worker against a disposable *_test DB.
-- Job workers intentionally get cross-tenant visibility only to bounded control
-- rows; they must not have privileges on app.orders or app.memberships.
DO $$
DECLARE n integer;
BEGIN
  SELECT count(*) INTO n FROM app.background_jobs
   WHERE id = '15000000-0000-4000-8000-000000000010';
  IF n <> 1 THEN RAISE EXCEPTION 'worker cannot read committed job control row'; END IF;
  IF has_table_privilege(current_user, 'app.orders', 'SELECT') THEN
    RAISE EXCEPTION 'job worker unexpectedly has business-table SELECT';
  END IF;
  IF has_table_privilege(current_user, 'app.memberships', 'SELECT') THEN
    RAISE EXCEPTION 'job worker unexpectedly has membership-table SELECT';
  END IF;
  IF (SELECT rolsuper OR rolbypassrls FROM pg_roles WHERE rolname = current_user) THEN
    RAISE EXCEPTION 'job worker must not be superuser or BYPASSRLS';
  END IF;
END $$;
