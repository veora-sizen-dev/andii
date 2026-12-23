import type { INestApplication } from '@nestjs/common';
import request from 'supertest';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { auth, closeApp, createTestApp, makeToken, type TestKeys } from './helpers.js';

describe('tenant isolation (e2e)', () => {
  let app: INestApplication;
  let keys: TestKeys;

  beforeAll(async () => {
    const created = await createTestApp();
    app = created.app;
    keys = created.keys;
  });

  afterAll(async () => closeApp(app));

  it('requires the tenant header', async () => {
    const token = await makeToken(keys);
    const response = await request(app.getHttpServer())
      .get('/v1/orders')
      .set('Authorization', `Bearer ${token}`)
      .expect(400);
    expect(response.body.code).toBe('tenant_required');
  });

  it('rejects a malformed tenant id before touching the database', async () => {
    const token = await makeToken(keys);
    const response = await auth(request(app.getHttpServer()).get('/v1/orders'), token, '../other').expect(400);
    expect(response.body.code).toBe('tenant_invalid');
  });

  it('rejects a header that does not match the token tenant', async () => {
    const token = await makeToken(keys, { tenant: 'tenant-a' });
    const response = await auth(request(app.getHttpServer()).get('/v1/orders'), token, 'tenant-b').expect(403);
    expect(response.body.code).toBe('tenant_mismatch');
  });

  it('returns only tenant-b rows to a tenant-b principal', async () => {
    const token = await makeToken(keys, { sub: 'user-3', tenant: 'tenant-b' });
    const response = await auth(request(app.getHttpServer()).get('/v1/orders'), token, 'tenant-b').expect(200);
    expect(response.body.total).toBe(1);
    expect(response.body.items.every((order: { tenantId: string }) => order.tenantId === 'tenant-b')).toBe(true);
  });

  it('returns 404 when a tenant-b principal guesses a tenant-a order id', async () => {
    const tenantAToken = await makeToken(keys, { sub: 'user-1', tenant: 'tenant-a' });
    const list = await auth(request(app.getHttpServer()).get('/v1/orders'), tenantAToken, 'tenant-a').expect(200);
    const orderId = list.body.items[0].id as string;

    const tenantBToken = await makeToken(keys, { sub: 'user-3', tenant: 'tenant-b' });
    const response = await auth(request(app.getHttpServer()).get(`/v1/orders/${orderId}`), tenantBToken, 'tenant-b').expect(404);
    expect(response.body.code).toBe('order_not_found');
  });

  it('keeps concurrent tenant requests in their own async context', async () => {
    const tenantA = await makeToken(keys, { sub: 'user-1', tenant: 'tenant-a' });
    const tenantB = await makeToken(keys, { sub: 'user-3', tenant: 'tenant-b' });
    const calls = Array.from({ length: 12 }, (_, index) =>
      index % 2 === 0
        ? auth(request(app.getHttpServer()).get('/v1/orders'), tenantA, 'tenant-a')
        : auth(request(app.getHttpServer()).get('/v1/orders'), tenantB, 'tenant-b'),
    );
    const responses = await Promise.all(calls);
    responses.forEach((response, index) => {
      expect(response.status).toBe(200);
      const expected = index % 2 === 0 ? 'tenant-a' : 'tenant-b';
      expect(response.body.items.every((order: { tenantId: string }) => order.tenantId === expected)).toBe(true);
    });
  });

  it('does not leak tenant A rows through pagination offsets', async () => {
    const token = await makeToken(keys, { sub: 'user-3', tenant: 'tenant-b' });
    const response = await auth(request(app.getHttpServer()).get('/v1/orders?offset=0&limit=100'), token, 'tenant-b').expect(200);
    expect(response.body.total).toBe(1);
    expect(response.body.items).toHaveLength(1);
  });
});
