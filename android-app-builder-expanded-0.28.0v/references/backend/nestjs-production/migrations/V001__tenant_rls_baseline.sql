-- Fresh-database baseline for the 0.14 reference RLS contract.
-- Roles must be provisioned by the DB administrator before this migration.
-- Migration identity must be able to SET ROLE saas_schema_owner and transfer
-- app.is_member() to saas_policy_owner. See ../README.md before use.

CREATE SCHEMA app AUTHORIZATION saas_schema_owner;

CREATE TABLE app.tenants (
  id text PRIMARY KEY,
  name text NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE app.memberships (
  tenant_id text NOT NULL REFERENCES app.tenants(id) ON DELETE CASCADE,
  user_id text NOT NULL,
  role text NOT NULL CHECK (role IN ('tenant-admin', 'member', 'auditor')),
  created_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (tenant_id, user_id)
);

CREATE TABLE app.orders (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id text NOT NULL REFERENCES app.tenants(id) ON DELETE CASCADE,
  owner_id text NOT NULL,
  status text NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'paid', 'cancelled')),
  currency char(3) NOT NULL,
  amount_cents integer NOT NULL CHECK (amount_cents >= 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE FUNCTION app.current_tenant() RETURNS text
LANGUAGE sql STABLE PARALLEL SAFE AS $$
  SELECT nullif(current_setting('app.tenant_id', true), '')
$$;

CREATE FUNCTION app.current_user() RETURNS text
LANGUAGE sql STABLE PARALLEL SAFE AS $$
  SELECT nullif(current_setting('app.user_id', true), '')
$$;

-- Non-login owner has only SELECT on memberships. Explicit RLS policy below
-- keeps this function working even though memberships uses FORCE ROW LEVEL SECURITY.
CREATE FUNCTION app.is_member(p_tenant_id text) RETURNS boolean
LANGUAGE sql STABLE SECURITY DEFINER
SET search_path = pg_catalog, app, pg_temp
AS $$
  SELECT p_tenant_id = app.current_tenant()
     AND EXISTS (
       SELECT 1 FROM app.memberships AS m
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

CREATE POLICY tenants_select ON app.tenants
  FOR SELECT TO saas_app
  USING (id = app.current_tenant() AND app.is_member(id));
CREATE POLICY memberships_select ON app.memberships
  FOR SELECT TO saas_app
  USING (tenant_id = app.current_tenant() AND user_id = app.current_user());
CREATE POLICY memberships_policy_owner_select ON app.memberships
  FOR SELECT TO saas_policy_owner USING (true);
CREATE POLICY orders_select ON app.orders
  FOR SELECT TO saas_app
  USING (tenant_id = app.current_tenant() AND app.is_member(tenant_id));
CREATE POLICY orders_insert ON app.orders
  FOR INSERT TO saas_app
  WITH CHECK (tenant_id = app.current_tenant()
              AND owner_id = app.current_user()
              AND app.is_member(tenant_id));
CREATE POLICY orders_update ON app.orders
  FOR UPDATE TO saas_app
  USING (tenant_id = app.current_tenant() AND app.is_member(tenant_id))
  WITH CHECK (tenant_id = app.current_tenant()
              AND owner_id = app.current_user()
              AND app.is_member(tenant_id));
CREATE POLICY orders_delete ON app.orders
  FOR DELETE TO saas_app
  USING (tenant_id = app.current_tenant() AND app.is_member(tenant_id));

CREATE INDEX orders_tenant_owner_created_idx
  ON app.orders (tenant_id, owner_id, created_at DESC);

ALTER TABLE app.tenants OWNER TO saas_schema_owner;
ALTER TABLE app.memberships OWNER TO saas_schema_owner;
ALTER TABLE app.orders OWNER TO saas_schema_owner;
ALTER FUNCTION app.current_tenant() OWNER TO saas_schema_owner;
ALTER FUNCTION app.current_user() OWNER TO saas_schema_owner;
ALTER FUNCTION app.is_member(text) OWNER TO saas_policy_owner;

GRANT USAGE ON SCHEMA app TO saas_app, saas_policy_owner;
GRANT SELECT ON app.tenants, app.memberships TO saas_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON app.orders TO saas_app;
GRANT SELECT ON app.memberships TO saas_policy_owner;
GRANT EXECUTE ON FUNCTION app.current_tenant(), app.current_user() TO saas_app, saas_policy_owner;
GRANT EXECUTE ON FUNCTION app.is_member(text) TO saas_app;
