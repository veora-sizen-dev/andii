import type { INestApplication } from '@nestjs/common';
import request from 'supertest';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { auth, closeApp, createTestApp, makeToken, type TestKeys } from './helpers.js';

describe('API contract (e2e)', () => {
  let app: INestApplication;
  let keys: TestKeys;

  beforeAll(async () => {
    const created = await createTestApp();
    app = created.app;
    keys = created.keys;
  });

  afterAll(async () => closeApp(app));

  it('serves public liveness without a token', async () => {
    const response = await request(app.getHttpServer()).get('/health/live').expect(200);
    expect(response.body.status).toBe('ok');
  });

  it('returns RFC 9457 problem+json with a request id', async () => {
    const response = await request(app.getHttpServer())
      .get('/v1/orders')
      .set('X-Request-Id', 'request-12345678')
      .expect(401);
    expect(response.headers['content-type']).toContain('application/problem+json');
    expect(response.headers['x-request-id']).toBe('request-12345678');
    expect(response.body).toMatchObject({
      type: expect.stringContaining('errors.example.com'),
      title: 'Unauthorized',
      status: 401,
      instance: '/v1/orders',
      code: 'missing_bearer_token',
      traceId: 'request-12345678',
    });
  });

  it('does not expose the Express fingerprint', async () => {
    const response = await request(app.getHttpServer()).get('/health/live').expect(200);
    expect(response.headers['x-powered-by']).toBeUndefined();
  });

  it('only serves the declared API version', async () => {
    const token = await makeToken(keys);
    await auth(request(app.getHttpServer()).get('/v1/orders'), token).expect(200);
    await auth(request(app.getHttpServer()).get('/v2/orders'), token).expect(404);
  });

  it('validates and clamps pagination parameters', async () => {
    const token = await makeToken(keys, { roles: ['tenant-admin'] });
    const invalid = await auth(request(app.getHttpServer()).get('/v1/orders?limit=abc'), token).expect(400);
    expect(invalid.body.code).toBe('invalid_query');

    const clamped = await auth(request(app.getHttpServer()).get('/v1/orders?limit=1000'), token).expect(200);
    expect(clamped.body.limit).toBe(100);

    const page = await auth(request(app.getHttpServer()).get('/v1/orders?limit=1&offset=1'), token).expect(200);
    expect(page.body.items).toHaveLength(1);
    expect(page.body.total).toBe(3);
    expect(page.body.offset).toBe(1);
  });

  it('publishes an OpenAPI 3 document with bearer and tenant security', async () => {
    const response = await request(app.getHttpServer()).get('/v1/openapi.json').expect(200);
    expect(response.body.openapi).toMatch(/^3\./);
    expect(response.body.paths).toHaveProperty('/v1/orders');
    expect(response.body.paths).toHaveProperty('/v1/orders/{id}');
    expect(response.body.components.securitySchemes.bearer).toMatchObject({ type: 'http', scheme: 'bearer' });
    expect(response.body.components.securitySchemes.tenant).toMatchObject({ type: 'apiKey', in: 'header', name: 'X-Tenant-Id' });
    expect(JSON.stringify(response.body)).toContain('429');
  });

  it('returns a problem document for unknown routes', async () => {
    const response = await request(app.getHttpServer()).get('/v1/not-a-route').expect(404);
    expect(response.body.code).toBe('not_found');
  });
});
