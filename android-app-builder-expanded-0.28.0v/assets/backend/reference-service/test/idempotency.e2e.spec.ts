import type { INestApplication } from '@nestjs/common';
import request from 'supertest';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { auth, closeApp, createTestApp, makeToken, type TestKeys } from './helpers.js';

const body = { currency: 'USD', items: [{ sku: 'sku-1', quantity: 2, unitAmountCents: 500 }] };

describe('idempotent writes (e2e)', () => {
  let app: INestApplication;
  let keys: TestKeys;

  beforeAll(async () => {
    const created = await createTestApp();
    app = created.app;
    keys = created.keys;
  });

  afterAll(async () => closeApp(app));

  it('requires an Idempotency-Key on a decorated POST', async () => {
    const token = await makeToken(keys);
    const response = await auth(request(app.getHttpServer()).post('/v1/orders'), token).send(body).expect(400);
    expect(response.body.code).toBe('idempotency_key_required');
  });

  it('replays the first response for the same key and body', async () => {
    const token = await makeToken(keys);
    const first = await auth(request(app.getHttpServer()).post('/v1/orders'), token)
      .set('Idempotency-Key', 'replay-key-0001')
      .send(body)
      .expect(201);
    const second = await auth(request(app.getHttpServer()).post('/v1/orders'), token)
      .set('Idempotency-Key', 'replay-key-0001')
      .send(body)
      .expect(201);
    expect(second.headers['idempotency-replayed']).toBe('true');
    expect(second.body.id).toBe(first.body.id);
  });

  it('rejects the same key with a different payload', async () => {
    const token = await makeToken(keys);
    await auth(request(app.getHttpServer()).post('/v1/orders'), token)
      .set('Idempotency-Key', 'conflict-key-0001')
      .send(body)
      .expect(201);
    const response = await auth(request(app.getHttpServer()).post('/v1/orders'), token)
      .set('Idempotency-Key', 'conflict-key-0001')
      .send({ ...body, currency: 'EUR' })
      .expect(409);
    expect(response.body.code).toBe('idempotency_conflict');
  });

  it('executes a concurrent retry once', async () => {
    const token = await makeToken(keys);
    const send = () =>
      auth(request(app.getHttpServer()).post('/v1/orders'), token)
        .set('Idempotency-Key', 'concurrent-key-0001')
        .send(body);
    const [first, second] = await Promise.all([send(), send()]);
    expect(first.status).toBe(201);
    expect(second.status).toBe(201);
    expect(first.body.id).toBe(second.body.id);
  });

  it('creates a new order for a different key', async () => {
    const token = await makeToken(keys);
    const first = await auth(request(app.getHttpServer()).post('/v1/orders'), token)
      .set('Idempotency-Key', 'different-key-0001')
      .send(body)
      .expect(201);
    const second = await auth(request(app.getHttpServer()).post('/v1/orders'), token)
      .set('Idempotency-Key', 'different-key-0002')
      .send(body)
      .expect(201);
    expect(second.body.id).not.toBe(first.body.id);
  });
});
