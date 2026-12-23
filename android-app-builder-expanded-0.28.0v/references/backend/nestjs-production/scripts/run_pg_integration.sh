#!/usr/bin/env bash
set -euo pipefail

: "${ALLOW_DISPOSABLE_DB_TESTS:?Set ALLOW_DISPOSABLE_DB_TESTS=YES only for an isolated disposable DB}"
[[ "$ALLOW_DISPOSABLE_DB_TESTS" == YES ]] || { echo 'Refusing: confirmation must equal YES' >&2; exit 2; }
: "${TEST_ADMIN_URL:?Set fixture-admin URL for disposable DB}"
: "${TEST_APP_URL:?Set saas_app URL}"
: "${TEST_OUTBOX_URL:?Set saas_outbox_worker URL}"
: "${TEST_JOB_URL:?Set saas_job_worker URL}"
command -v psql >/dev/null || { echo 'psql is required' >&2; exit 2; }

query() { psql "$1" -X -v ON_ERROR_STOP=1 -Atqc "$2"; }
db_name="$(query "$TEST_ADMIN_URL" 'SELECT current_database()')"
[[ "$db_name" == *_test ]] || { echo "Refusing database name not ending _test: $db_name" >&2; exit 2; }
for url in "$TEST_APP_URL" "$TEST_OUTBOX_URL" "$TEST_JOB_URL"; do
  current="$(query "$url" 'SELECT current_database()')"
  [[ "$current" == "$db_name" ]] || { echo 'Refusing: runtime URLs do not share the same test DB' >&2; exit 2; }
done
[[ "$(query "$TEST_APP_URL" 'SELECT current_user')" == saas_app ]] || { echo 'TEST_APP_URL must connect as saas_app' >&2; exit 2; }
[[ "$(query "$TEST_OUTBOX_URL" 'SELECT current_user')" == saas_outbox_worker ]] || { echo 'TEST_OUTBOX_URL must connect as saas_outbox_worker' >&2; exit 2; }
[[ "$(query "$TEST_JOB_URL" 'SELECT current_user')" == saas_job_worker ]] || { echo 'TEST_JOB_URL must connect as saas_job_worker' >&2; exit 2; }

root="$(cd "$(dirname "$0")/.." && pwd)"
echo "Using pre-migrated disposable database: $db_name (no reset/drop performed)"
psql "$TEST_ADMIN_URL" -X -v ON_ERROR_STOP=1 -f "$root/fixtures/tenant-seed.sql"
psql "$TEST_APP_URL" -X -v ON_ERROR_STOP=1 -f "$root/tests/tenant-and-idempotency.sql"
psql "$TEST_APP_URL" -X -v ON_ERROR_STOP=1 -f "$root/tests/outbox-producer.sql"
psql "$TEST_OUTBOX_URL" -X -v ON_ERROR_STOP=1 -f "$root/tests/outbox-lease.sql"
psql "$TEST_JOB_URL" -X -v ON_ERROR_STOP=1 -f "$root/tests/job-worker-isolation.sql"
echo 'SQL integration fixtures passed. This is not production isolation/load/recovery evidence.'
