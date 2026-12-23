import { Injectable } from '@nestjs/common';
import { randomUUID } from 'node:crypto';
import type { Principal } from '../auth/auth.types.js';
import { PolicyEngine } from '../authz/policy-engine.js';
import { ProblemError } from '../common/problem.js';
import { TenantContext } from '../tenancy/tenant-context.js';
import type { CreateOrderDto, Order } from './order.types.js';
import { OrdersRepository } from './orders.repository.js';
import { Outbox } from './outbox.js';

const MAX_LIMIT = 100;

@Injectable()
export class OrdersService {
  constructor(
    private readonly repository: OrdersRepository,
    private readonly policies: PolicyEngine,
    private readonly tenants: TenantContext,
    private readonly outbox: Outbox,
  ) {}

  list(principal: Principal, limit = 20, offset = 0): { items: Order[]; total: number; limit: number; offset: number } {
    const tenantId = this.tenants.require().tenantId;
    const all = this.repository
      .list(tenantId)
      .filter((order) => this.policies.can(principal, 'orders:read', order).allowed)
      .sort((a, b) => b.createdAt.localeCompare(a.createdAt));
    const safeLimit = Math.min(Math.max(1, Math.trunc(limit)), MAX_LIMIT);
    const safeOffset = Math.max(0, Math.trunc(offset));
    return { items: all.slice(safeOffset, safeOffset + safeLimit), total: all.length, limit: safeLimit, offset: safeOffset };
  }

  get(principal: Principal, id: string): Order {
    const tenantId = this.tenants.require().tenantId;
    const order = this.repository.findById(tenantId, id);
    if (!order) throw new ProblemError(404, 'order_not_found', 'Order not found.');
    this.policies.assert(principal, 'orders:read', order);
    return order;
  }

  create(principal: Principal, dto: CreateOrderDto): Order {
    const tenantId = this.tenants.require().tenantId;
    this.policies.assert(principal, 'orders:write');

    const errors = validate(dto);
    if (errors.length) throw new ProblemError(400, 'validation_failed', 'The order payload is invalid.', errors);

    const items = dto.items!.map((item) => ({
      sku: item.sku!,
      quantity: item.quantity!,
      unitAmountCents: item.unitAmountCents!,
    }));
    const amountCents = items.reduce((sum, item) => sum + item.quantity * item.unitAmountCents, 0);
    const order: Order = {
      id: randomUUID(),
      tenantId,
      ownerId: principal.sub,
      status: 'pending',
      currency: (dto.currency ?? 'USD').toUpperCase(),
      items,
      amountCents,
      createdAt: new Date().toISOString(),
    };
    this.repository.save(tenantId, order);
    this.outbox.add(tenantId, 'order.created', { orderId: order.id, ownerId: order.ownerId, amountCents });
    return order;
  }

  delete(principal: Principal, id: string): void {
    const tenantId = this.tenants.require().tenantId;
    const order = this.repository.findById(tenantId, id);
    if (!order) throw new ProblemError(404, 'order_not_found', 'Order not found.');
    this.policies.assert(principal, 'orders:delete', order);
    this.repository.delete(tenantId, id);
    this.outbox.add(tenantId, 'order.deleted', { orderId: id });
  }
}

function validate(dto: CreateOrderDto): Array<{ field: string; message: string }> {
  const errors: Array<{ field: string; message: string }> = [];
  if (dto.currency !== undefined && !/^[A-Za-z]{3}$/.test(dto.currency)) {
    errors.push({ field: 'currency', message: 'Must be a three-letter ISO 4217 code.' });
  }
  if (!Array.isArray(dto.items) || dto.items.length === 0 || dto.items.length > 50) {
    errors.push({ field: 'items', message: 'Must contain between 1 and 50 items.' });
    return errors;
  }
  dto.items.forEach((item, index) => {
    if (!item.sku || !/^[a-z0-9][a-z0-9-]{1,63}$/.test(item.sku)) {
      errors.push({ field: `items[${index}].sku`, message: 'Must be a lowercase SKU.' });
    }
    if (!Number.isInteger(item.quantity) || (item.quantity ?? 0) < 1 || (item.quantity ?? 0) > 1000) {
      errors.push({ field: `items[${index}].quantity`, message: 'Must be an integer between 1 and 1000.' });
    }
    if (!Number.isInteger(item.unitAmountCents) || (item.unitAmountCents ?? -1) < 0) {
      errors.push({ field: `items[${index}].unitAmountCents`, message: 'Must be a non-negative integer.' });
    }
  });
  return errors;
}
