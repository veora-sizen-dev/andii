#!/usr/bin/env bash
set -euo pipefail

: "${ALLOW_DISPOSABLE_DB_TESTS:?Set ALLOW_DISPOSABLE_DB_TESTS=YES only for isolated test infrastructure}"
: "${ALLOW_RESTORE_DB_CREATE_DROP:?Set ALLOW_RESTORE_DB_CREATE_DROP=YES to permit create/drop of a new restore-test DB}"
[[ "$ALLOW_DISPOSABLE_DB_TESTS" == YES && "$ALLOW_RESTORE_DB_CREATE_DROP" == YES ]] || { echo 'Refusing without both explicit confirmations' >&2; exit 2; }
: "${TEST_ADMIN_URL:?Set source disposable *_test database URL}"
: "${RESTORE_ADMIN_URL:?Set maintenance database URL for isolated test server}"
command -v pg_dump >/dev/null && command -v pg_restore >/dev/null && command -v createdb >/dev/null && command -v dropdb >/dev/null && command -v psql >/dev/null || { echo 'PostgreSQL client tools are required' >&2; exit 2; }
source_db="$(psql "$TEST_ADMIN_URL" -X -v ON_ERROR_STOP=1 -Atqc 'SELECT current_database()')"
[[ "$source_db" == *_test ]] || { echo "Refusing source DB not ending _test: $source_db" >&2; exit 2; }

restore_db="saas_restore_test_$(python3 -c 'import uuid; print(uuid.uuid4().hex[:12])')"
restore_url="$(python3 - "$RESTORE_ADMIN_URL" "$restore_db" <<'PY'
import sys
from urllib.parse import urlsplit, urlunsplit, quote
u=urlsplit(sys.argv[1])
if u.scheme not in ('postgres','postgresql') or not u.netloc:
    raise SystemExit('RESTORE_ADMIN_URL must be a PostgreSQL URI')
print(urlunsplit((u.scheme,u.netloc,'/'+quote(sys.argv[2]),u.query,u.fragment)))
PY
)"
backup="$(mktemp "${TMPDIR:-/tmp}/saas-pg-backup.XXXXXX.dump")"
created=0
cleanup() {
  rm -f "$backup"
  if [[ "$created" == 1 ]]; then
    dropdb --maintenance-db="$RESTORE_ADMIN_URL" --if-exists "$restore_db"
  fi
}
trap cleanup EXIT

pg_dump --format=custom --no-owner --no-acl --file="$backup" "$TEST_ADMIN_URL"
pg_restore --list "$backup" >/dev/null
createdb --maintenance-db="$RESTORE_ADMIN_URL" "$restore_db"
created=1
pg_restore --exit-on-error --no-owner --no-acl --dbname="$restore_url" "$backup"
# Verify the restored schema catalog, without bypassing RLS to inspect tenant rows.
count="$(psql "$restore_url" -X -v ON_ERROR_STOP=1 -Atqc "SELECT count(*) FROM pg_catalog.pg_class c JOIN pg_catalog.pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='app' AND c.relkind='r'")"
[[ "$count" -ge 7 ]] || { echo "Restore incomplete: expected app tables, found $count" >&2; exit 1; }
echo "Restore smoke passed: $source_db -> isolated $restore_db ($count app tables); target will be dropped by cleanup."
