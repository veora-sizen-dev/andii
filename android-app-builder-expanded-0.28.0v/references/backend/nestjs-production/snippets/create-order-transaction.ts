/* Illustrative adapter example; compile and integrate behind existing Nest provider tokens. */
import { createHash, randomUUID } from 'node:crypto';
import type { PoolClient } from 'pg';
import { inTenantTransaction, type TrustedTenantContext } from './pool-and-tenant-transaction.js';

export interface CreateOrderInput {
  readonly currency: string;
  readonly amountCents: number;
  readonly idempotencyKey: string;
}
export interface OrderResponse {
  readonly id: string;
  readonly tenantId: string;
  readonly ownerId: string;
  readonly status: 'pending';
  readonly currency: string;
  readonly amountCents: number;
}

export class IdempotencyPayloadConflict extends Error {}
export class IncompleteIdempotencyRecord extends Error {}

function canonicalDigest(input: CreateOrderInput): Buffer {
  // Canonical field order/version is part of the API contract. Do not hash the raw
  // body bytes if semantic normalization (currency casing etc.) is permitted.
  const bytes = JSON.stringify({
    schemaVersion: 1,
    currency: input.currency.toUpperCase(),
    amountCents: input.amountCents,
  });
  return createHash('sha256').update(bytes, 'utf8').digest();
}

export async function createOrder(
  context: TrustedTenantContext,
  input: CreateOrderInput,
): Promise<{ response: OrderResponse; replayed: boolean }> {
  const digest = canonicalDigest(input);
  const routeKey = 'POST /v1/orders';
  return inTenantTransaction(context, async (client: PoolClient) => {
    const reservation = await client.query(
      `INSERT INTO app.idempotency_records
         (tenant_id, actor_id, route_key, idempotency_key, request_sha256,
          state, expires_at)
       VALUES ($1, $2, $3, $4, $5, 'in_progress', clock_timestamp() + interval '24 hours')
       ON CONFLICT DO NOTHING
       RETURNING idempotency_key`,
      [context.tenantId, context.userId, routeKey, input.idempotencyKey, digest],
    );

    if (reservation.rowCount === 0) {
      // Separate statement obtains a fresh READ COMMITTED snapshot after any
      // concurrent unique-key inserter commits. Lock keeps response stable.
      const previous = await client.query(
        `SELECT request_sha256, state, response_status, response_body
           FROM app.idempotency_records
          WHERE tenant_id = $1 AND actor_id = $2 AND route_key = $3 AND idempotency_key = $4
          FOR UPDATE`,
        [context.tenantId, context.userId, routeKey, input.idempotencyKey],
      );
      const row = previous.rows[0];
      if (!row) throw new Error('idempotency conflict disappeared; retry transaction');
      if (!Buffer.from(row.request_sha256).equals(digest)) throw new IdempotencyPayloadConflict();
      if (row.state !== 'completed' || row.response_body === null) throw new IncompleteIdempotencyRecord();
      return { response: row.response_body as OrderResponse, replayed: true };
    }

    const id = randomUUID();
    const response: OrderResponse = {
      id,
      tenantId: context.tenantId,
      ownerId: context.userId,
      status: 'pending',
      currency: input.currency.toUpperCase(),
      amountCents: input.amountCents,
    };
    await client.query(
      `INSERT INTO app.orders (id, tenant_id, owner_id, status, currency, amount_cents)
       VALUES ($1, $2, $3, 'pending', $4, $5)`,
      [id, context.tenantId, context.userId, response.currency, input.amountCents],
    );
    await client.query(
      `INSERT INTO app.outbox_events
         (tenant_id, event_type, aggregate_type, aggregate_id, payload)
       VALUES ($1, 'order.created', 'order', $2, $3::jsonb)`,
      [context.tenantId, id, JSON.stringify({ orderId: id })],
    );
    await client.query(
      `UPDATE app.idempotency_records
          SET state = 'completed', response_status = 201, response_body = $5::jsonb
        WHERE tenant_id = $1 AND actor_id = $2 AND route_key = $3 AND idempotency_key = $4`,
      [context.tenantId, context.userId, routeKey, input.idempotencyKey, JSON.stringify(response)],
    );
    return { response, replayed: false };
  });
}

/*
All writes and exact replay response share one PoolClient transaction. The API
adapter must translate IdempotencyPayloadConflict to 409 and must not return
before the transaction commits. This short example does not cover retrying
serialization/deadlock SQLSTATEs, schema-specific response migrations, order
validation, authz, cancellation, or integration with the existing Nest module.
*/
