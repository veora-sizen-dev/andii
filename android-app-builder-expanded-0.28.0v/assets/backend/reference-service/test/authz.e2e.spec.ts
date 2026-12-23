import type { INestApplication } from '@nestjs/common';
import request from 'supertest';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { auth, closeApp, createTestApp, makeKeys, makeToken, type TestKeys } from './helpers.js';

const validOrder = {
  currency: 'USD',
  items: [{ sku: 'sku-1', quantity: 2, unitAmountCents: 500 }],
};

describe('authentication and authorization (e2e)', () => {
  let app: INestApplication;
  let keys: TestKeys;

  beforeAll(async () => {
    const created = await createTestApp();
    app = created.app;
    keys = created.keys;
  });

  afterAll(async () => closeApp(app));

  it('rejects a missing bearer token with a problem document', async () => {
    const response = await request(app.getHttpServer()).get('/v1/orders').expect(401);
    expect(response.headers['content-type']).toContain('application/problem+json');
    expect(response.body.code).toBe('missing_bearer_token');
  });

  it('rejects a token signed by another key', async () => {
    const other = await makeKeys('other-key');
    const token = await makeToken(other);
    const response = await auth(request(app.getHttpServer()).get('/v1/orders'), token).expect(401);
    expect(response.body.code).toBe('invalid_token');
  });

  it('filters a member list to their own orders', async () => {
    const token = await makeToken(keys, { sub: 'user-1', roles: ['member'] });
    const response = await auth(request(app.getHttpServer()).get('/v1/orders'), token).expect(200);
    expect(response.body.total).toBe(2);
    expect(response.body.items.every((order: { ownerId: string }) => order.ownerId === 'user-1')).toBe(true);
  });

  it('returns 403 when a member requests another user order by id', async () => {
    const admin = await makeToken(keys, { sub: 'admin-1', roles: ['tenant-admin'] });
    const list = await auth(request(app.getHttpServer()).get('/v1/orders'), admin).expect(200);
    const otherOrder = list.body.items.find((order: { ownerId: string }) => order.ownerId === 'user-2');

    const member = await makeToken(keys, { sub: 'user-1', roles: ['member'] });
    const response = await auth(request(app.getHttpServer()).get(`/v1/orders/${otherOrder.id}`), member).expect(403);
    expect(response.body.code).toBe('forbidden');
    expect(response.body.detail).toContain('not_owner');
  });

  it('lets an auditor read all orders but not create one', async () => {
    const auditor = await makeToken(keys, { sub: 'auditor-1', roles: ['auditor'] });
    const list = await auth(request(app.getHttpServer()).get('/v1/orders'), auditor).expect(200);
    expect(list.body.total).toBe(3);

    const response = await auth(request(app.getHttpServer()).post('/v1/orders'), auditor)
      .set('Idempotency-Key', 'auditor-write-0001')
      .send(validOrder)
      .expect(403);
    expect(response.body.detail).toContain('role_missing');
  });

  it('lets a tenant-admin delete an order and a member cannot', async () => {
    const admin = await makeToken(keys, { sub: 'admin-1', roles: ['tenant-admin'] });
    const list = await auth(request(app.getHttpServer()).get('/v1/orders'), admin).expect(200);
    const target = list.body.items[0];

    const member = await makeToken(keys, { sub: 'user-1', roles: ['member'] });
    await auth(request(app.getHttpServer()).delete(`/v1/orders/${target.id}`), member).expect(403);
    await auth(request(app.getHttpServer()).delete(`/v1/orders/${target.id}`), admin).expect(204);
    await auth(request(app.getHttpServer()).get(`/v1/orders/${target.id}`), admin).expect(404);
  });

  it('creates an order for the authenticated subject', async () => {
    const member = await makeToken(keys, { sub: 'user-1', roles: ['member'] });
    const response = await auth(request(app.getHttpServer()).post('/v1/orders'), member)
      .set('Idempotency-Key', 'create-order-0001')
      .send(validOrder)
      .expect(201);
    expect(response.body).toMatchObject({ ownerId: 'user-1', tenantId: 'tenant-a', amountCents: 1000 });
  });

  it('protects the outbox admin route', async () => {
    const member = await makeToken(keys, { sub: 'user-1', roles: ['member'] });
    await auth(request(app.getHttpServer()).get('/v1/admin/outbox'), member).expect(403);

    const admin = await makeToken(keys, { sub: 'admin-1', roles: ['tenant-admin'] });
    const response = await auth(request(app.getHttpServer()).get('/v1/admin/outbox'), admin).expect(200);
    expect(response.body).toHaveProperty('pending');
  });

  it('rejects an unknown role by default', async () => {
    const token = await makeToken(keys, { sub: 'intern-1', roles: ['intern'] });
    const response = await auth(request(app.getHttpServer()).get('/v1/orders'), token).expect(403);
    expect(response.body.detail).toContain('role_missing');
  });
});
