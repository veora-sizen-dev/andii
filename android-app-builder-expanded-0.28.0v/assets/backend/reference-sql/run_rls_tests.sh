#!/usr/bin/env bash
# Provision a throwaway database, apply the RLS schema, seed two tenants, and
# run the pytest suite as the unprivileged application role.
set -euo pipefail
cd "$(dirname "$0")"

PSQL=(sudo -u postgres psql -v ON_ERROR_STOP=1)

"${PSQL[@]}" -d postgres -c "DROP DATABASE IF EXISTS saas_rls" >/dev/null
"${PSQL[@]}" -d postgres -c "DROP ROLE IF EXISTS saas_app" >/dev/null
"${PSQL[@]}" -d postgres -c "CREATE ROLE saas_app LOGIN PASSWORD 'saas_app'" >/dev/null
"${PSQL[@]}" -d postgres -c "CREATE DATABASE saas_rls OWNER postgres" >/dev/null
"${PSQL[@]}" -d saas_rls -f schema.sql >/dev/null
"${PSQL[@]}" -d saas_rls <<'SQL' >/dev/null
INSERT INTO app.tenants (id, name) VALUES ('tenant-a','Tenant A'), ('tenant-b','Tenant B');
INSERT INTO app.memberships (tenant_id, user_id, role) VALUES
  ('tenant-a','user-1','member'),
  ('tenant-a','admin-1','tenant-admin'),
  ('tenant-b','user-3','member');
INSERT INTO app.orders (tenant_id, owner_id, currency, amount_cents, created_at) VALUES
  ('tenant-a','user-1','USD',1000,'2026-01-01T10:00:00Z'),
  ('tenant-a','user-2','USD',2000,'2026-01-02T10:00:00Z'),
  ('tenant-b','user-3','EUR',3000,'2026-01-03T10:00:00Z');
SQL

RLS_DSN="host=127.0.0.1 port=5432 dbname=saas_rls user=saas_app password=saas_app" \
  python3 -m pytest -q test_rls.py
