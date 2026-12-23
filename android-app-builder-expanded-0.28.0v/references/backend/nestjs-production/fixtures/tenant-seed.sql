-- Synthetic fixture only. Run as a dedicated test-fixture administrator in *_test.
INSERT INTO app.tenants (id, name) VALUES
  ('skill15-tenant-a', 'Synthetic Tenant A'),
  ('skill15-tenant-b', 'Synthetic Tenant B')
ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name;

INSERT INTO app.memberships (tenant_id, user_id, role) VALUES
  ('skill15-tenant-a', 'skill15-user-a', 'tenant-admin'),
  ('skill15-tenant-b', 'skill15-user-b', 'tenant-admin')
ON CONFLICT (tenant_id, user_id) DO UPDATE SET role = EXCLUDED.role;

INSERT INTO app.orders (id, tenant_id, owner_id, status, currency, amount_cents)
VALUES
  ('15000000-0000-4000-8000-000000000001', 'skill15-tenant-a', 'skill15-user-a', 'pending', 'USD', 1250),
  ('15000000-0000-4000-8000-000000000002', 'skill15-tenant-b', 'skill15-user-b', 'pending', 'USD', 2500)
ON CONFLICT (id) DO UPDATE SET
  tenant_id = EXCLUDED.tenant_id,
  owner_id = EXCLUDED.owner_id,
  status = EXCLUDED.status,
  currency = EXCLUDED.currency,
  amount_cents = EXCLUDED.amount_cents;
