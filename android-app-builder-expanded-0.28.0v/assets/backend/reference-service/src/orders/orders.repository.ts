import { Injectable } from '@nestjs/common';
import { randomUUID } from 'node:crypto';
import type { Order } from './order.types.js';

/**
 * Every method takes a tenant id. There is no `findById(id)` overload and no
 * ambient "current tenant" default, so a caller cannot accidentally read across
 * tenants by forgetting an argument.
 */
@Injectable()
export class OrdersRepository {
  private readonly orders = new Map<string, Map<string, Order>>();

  constructor() {
    this.seed('tenant-a', [
      this.make('tenant-a', 'user-1', 1000, '2026-01-01T10:00:00.000Z'),
      this.make('tenant-a', 'user-2', 2000, '2026-01-02T10:00:00.000Z'),
      this.make('tenant-a', 'user-1', 3000, '2026-01-03T10:00:00.000Z'),
    ]);
    this.seed('tenant-b', [
      this.make('tenant-b', 'user-3', 5000, '2026-01-01T10:00:00.000Z'),
    ]);
  }

  list(tenantId: string): Order[] {
    return [...(this.orders.get(tenantId)?.values() ?? [])];
  }

  findById(tenantId: string, id: string): Order | undefined {
    return this.orders.get(tenantId)?.get(id);
  }

  save(tenantId: string, order: Order): Order {
    if (order.tenantId !== tenantId) throw new Error('Refusing to save an order into another tenant');
    const bucket = this.orders.get(tenantId) ?? new Map<string, Order>();
    bucket.set(order.id, order);
    this.orders.set(tenantId, bucket);
    return order;
  }

  delete(tenantId: string, id: string): boolean {
    return this.orders.get(tenantId)?.delete(id) ?? false;
  }

  private seed(tenantId: string, orders: Order[]): void {
    const bucket = new Map<string, Order>();
    for (const order of orders) bucket.set(order.id, order);
    this.orders.set(tenantId, bucket);
  }

  private make(tenantId: string, ownerId: string, amountCents: number, createdAt: string): Order {
    return {
      id: randomUUID(),
      tenantId,
      ownerId,
      status: 'pending',
      currency: 'USD',
      items: [{ sku: 'demo-sku', quantity: 1, unitAmountCents: amountCents }],
      amountCents,
      createdAt,
    };
  }
}
