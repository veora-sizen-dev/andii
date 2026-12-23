import type { INestApplication } from '@nestjs/common';
import request from 'supertest';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { auth, closeApp, createTestApp, makeToken, type TestKeys } from './helpers.js';

describe('rate limiting (e2e)', () => {
  let app: INestApplication;
  let keys: TestKeys;

  beforeEach(async () => {
    const created = await createTestApp({
      readRateLimit: { capacity: 3, refillPerSecond: 0.001 },
      writeRateLimit: { capacity: 2, refillPerSecond: 0.001 },
    });
    app = created.app;
    keys = created.keys;
  });

  afterEach(async () => closeApp(app));

  it('allows a read burst of three and refuses the fourth with headers', async () => {
    const token = await makeToken(keys, { sub: 'user-1' });
    for (let index = 0; index < 3; index += 1) {
      await auth(request(app.getHttpServer()).get('/v1/orders'), token).expect(200);
    }
    const response = await auth(request(app.getHttpServer()).get('/v1/orders'), token).expect(429);
    expect(response.headers['x-ratelimit-limit']).toBe('3');
    expect(response.headers['x-ratelimit-remaining']).toBe('0');
    expect(response.headers['retry-after']).toBeDefined();
    expect(response.body.code).toBe('rate_limited');
  });

  it('does not share a read budget across tenants', async () => {
    const tenantA = await makeToken(keys, { sub: 'user-1', tenant: 'tenant-a' });
    const tenantB = await makeToken(keys, { sub: 'user-3', tenant: 'tenant-b' });
    for (let index = 0; index < 3; index += 1) {
      await auth(request(app.getHttpServer()).get('/v1/orders'), tenantA, 'tenant-a').expect(200);
    }
    await auth(request(app.getHttpServer()).get('/v1/orders'), tenantB, 'tenant-b').expect(200);
  });

  it('applies a smaller write budget', async () => {
    const token = await makeToken(keys, { sub: 'user-1' });
    const body = { items: [{ sku: 'sku-1', quantity: 1, unitAmountCents: 100 }] };
    for (let index = 0; index < 2; index += 1) {
      await auth(request(app.getHttpServer()).post('/v1/orders'), token)
        .set('Idempotency-Key', `write-budget-000${index}`)
        .send(body)
        .expect(201);
    }
    await auth(request(app.getHttpServer()).post('/v1/orders'), token)
      .set('Idempotency-Key', 'write-budget-0002')
      .send(body)
      .expect(429);
  });

  it('does not subject-limit public health checks', async () => {
    for (let index = 0; index < 10; index += 1) {
      await request(app.getHttpServer()).get('/health/live').expect(200);
    }
  });
});
