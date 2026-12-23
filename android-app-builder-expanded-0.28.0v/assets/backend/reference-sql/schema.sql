-- PostgreSQL Row-Level Security reference for multi-tenant SaaS.
-- Run as a database owner (not as the application role).
-- The application connects as saas_app and sets two session variables per transaction:
--   app.tenant_id  - tenant selected by the authenticated request
--   app.user_id    - stable subject identifier from the verified token
-- Policies combine tenant isolation with membership and ownership checks so a
-- compromised application query cannot read another tenant's rows.

CREATE SCHEMA IF NOT EXISTS app;

CREATE TABLE IF NOT EXISTS app.tenants (
  id          text PRIMARY KEY,
  name        text NOT NULL,
  created_at  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS app.memberships (
  tenant_id   text NOT NULL REFERENCES app.tenants(id) ON DELETE CASCADE,
  user_id     text NOT NULL,
  role        text NOT NULL CHECK (role IN ('tenant-admin', 'member', 'auditor')),
  created_at  timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (tenant_id, user_id)
);

CREATE TABLE IF NOT EXISTS app.orders (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id        text NOT NULL REFERENCES app.tenants(id) ON DELETE CASCADE,
  owner_id         text NOT NULL,
  status           text NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'paid', 'cancelled')),
  currency         char(3) NOT NULL,
  amount_cents     integer NOT NULL CHECK (amount_cents >= 0),
  created_at       timestamptz NOT NULL DEFAULT now()
);

-- Session helpers. Missing or empty settings yield NULL, which makes every
-- policy false rather than falling back to a permissive default.
CREATE OR REPLACE FUNCTION app.current_tenant() RETURNS text
LANGUAGE sql STABLE AS $$
  SELECT nullif(current_setting('app.tenant_id', true), '')
$$;

CREATE OR REPLACE FUNCTION app.current_user() RETURNS text
LANGUAGE sql STABLE AS $$
  SELECT nullif(current_setting('app.user_id', true), '')
$$;

CREATE OR REPLACE FUNCTION app.is_member(p_tenant_id text) RETURNS boolean
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = app, pg_temp AS $$
  SELECT EXISTS (
    SELECT 1
      FROM app.memberships m
     WHERE m.tenant_id = p_tenant_id
       AND m.user_id = app.current_user()
  )
$$;

ALTER TABLE app.tenants ENABLE ROW LEVEL SECURITY;
ALTER TABLE app.tenants FORCE ROW LEVEL SECURITY;
ALTER TABLE app.memberships ENABLE ROW LEVEL SECURITY;
ALTER TABLE app.memberships FORCE ROW LEVEL SECURITY;
ALTER TABLE app.orders ENABLE ROW LEVEL SECURITY;
ALTER TABLE app.orders FORCE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS tenants_select ON app.tenants;
CREATE POLICY tenants_select ON app.tenants
  FOR SELECT TO saas_app
  USING (id = app.current_tenant() AND app.is_member(id));

DROP POLICY IF EXISTS memberships_select ON app.memberships;
CREATE POLICY memberships_select ON app.memberships
  FOR SELECT TO saas_app
  USING (tenant_id = app.current_tenant() AND user_id = app.current_user());

DROP POLICY IF EXISTS orders_select ON app.orders;
CREATE POLICY orders_select ON app.orders
  FOR SELECT TO saas_app
  USING (tenant_id = app.current_tenant() AND app.is_member(tenant_id));

DROP POLICY IF EXISTS orders_insert ON app.orders;
CREATE POLICY orders_insert ON app.orders
  FOR INSERT TO saas_app
  WITH CHECK (
    tenant_id = app.current_tenant()
    AND owner_id = app.current_user()
    AND app.is_member(tenant_id)
  );

DROP POLICY IF EXISTS orders_update ON app.orders;
CREATE POLICY orders_update ON app.orders
  FOR UPDATE TO saas_app
  USING (tenant_id = app.current_tenant() AND app.is_member(tenant_id))
  WITH CHECK (
    tenant_id = app.current_tenant()
    AND owner_id = app.current_user()
    AND app.is_member(tenant_id)
  );

DROP POLICY IF EXISTS orders_delete ON app.orders;
CREATE POLICY orders_delete ON app.orders
  FOR DELETE TO saas_app
  USING (tenant_id = app.current_tenant() AND app.is_member(tenant_id));

CREATE INDEX IF NOT EXISTS orders_tenant_owner_created_idx
  ON app.orders (tenant_id, owner_id, created_at DESC);

GRANT USAGE ON SCHEMA app TO saas_app;
GRANT SELECT ON app.tenants, app.memberships TO saas_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON app.orders TO saas_app;
GRANT EXECUTE ON FUNCTION app.current_tenant(), app.current_user(), app.is_member(text) TO saas_app;
