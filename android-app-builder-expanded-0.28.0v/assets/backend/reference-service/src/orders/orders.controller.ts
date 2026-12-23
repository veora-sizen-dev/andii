import {
  Body,
  Controller,
  Delete,
  Get,
  HttpCode,
  Param,
  Post,
  Query,
} from '@nestjs/common';
import {
  ApiBearerAuth,
  ApiBody,
  ApiHeader,
  ApiOperation,
  ApiQuery,
  ApiResponse,
  ApiTags,
} from '@nestjs/swagger';
import { CurrentPrincipal } from '../auth/auth.decorators.js';
import type { Principal } from '../auth/auth.types.js';
import { RequirePermission } from '../authz/policy-engine.js';
import { ProblemError } from '../common/problem.js';
import { Idempotent } from '../idempotency/idempotency.interceptor.js';
import type { CreateOrderDto } from './order.types.js';
import { OrdersService } from './orders.service.js';

function integerParam(value: string | undefined, fallback: number, name: string): number {
  if (value === undefined) return fallback;
  if (!/^\d+$/.test(value)) throw new ProblemError(400, 'invalid_query', `${name} must be a non-negative integer.`);
  return Number(value);
}

@ApiTags('orders')
@ApiBearerAuth('bearer')
@ApiHeader({ name: 'X-Tenant-Id', required: true, description: 'Must match the tenant claim in the token.' })
@RequirePermission('orders:read')
@Controller({ path: 'orders', version: '1' })
export class OrdersController {
  constructor(private readonly orders: OrdersService) {}

  @Get()
  @ApiOperation({ summary: 'List orders visible to the caller in the current tenant' })
  @ApiQuery({ name: 'limit', required: false, schema: { type: 'integer', minimum: 1, maximum: 100, default: 20 } })
  @ApiQuery({ name: 'offset', required: false, schema: { type: 'integer', minimum: 0, default: 0 } })
  @ApiResponse({ status: 200, description: 'Tenant-scoped, policy-filtered page.' })
  @ApiResponse({ status: 401, description: 'Missing or invalid bearer token (problem+json).' })
  @ApiResponse({ status: 403, description: 'Tenant mismatch or missing permission (problem+json).' })
  @ApiResponse({ status: 429, description: 'Rate limit exhausted (Retry-After is set).' })
  list(@CurrentPrincipal() principal: Principal, @Query('limit') limit?: string, @Query('offset') offset?: string) {
    return this.orders.list(principal, integerParam(limit, 20, 'limit'), integerParam(offset, 0, 'offset'));
  }

  @Post()
  @HttpCode(201)
  @RequirePermission('orders:write')
  @Idempotent()
  @ApiHeader({ name: 'Idempotency-Key', required: true, description: 'Stable key for safe retries of this create request.' })
  @ApiOperation({ summary: 'Create an order (requires Idempotency-Key)' })
  @ApiBody({
    schema: {
      type: 'object',
      required: ['items'],
      properties: {
        currency: { type: 'string', minLength: 3, maxLength: 3, default: 'USD' },
        items: {
          type: 'array',
          minItems: 1,
          maxItems: 100,
          items: {
            type: 'object',
            required: ['sku', 'quantity', 'unitAmountCents'],
            properties: {
              sku: { type: 'string', minLength: 1, maxLength: 64 },
              quantity: { type: 'integer', minimum: 1, maximum: 1000 },
              unitAmountCents: { type: 'integer', minimum: 0 },
            },
          },
        },
      },
    },
  })
  @ApiResponse({ status: 201, description: 'Created, or replayed from the idempotency store.' })
  @ApiResponse({ status: 400, description: 'Invalid body or Idempotency-Key (problem+json).' })
  @ApiResponse({ status: 401, description: 'Missing or invalid bearer token (problem+json).' })
  @ApiResponse({ status: 403, description: 'Tenant mismatch or missing permission (problem+json).' })
  @ApiResponse({ status: 409, description: 'Idempotency-Key reused with a different request (problem+json).' })
  @ApiResponse({ status: 429, description: 'Rate limit exhausted (Retry-After is set).' })
  create(@CurrentPrincipal() principal: Principal, @Body() dto: CreateOrderDto) {
    return this.orders.create(principal, dto);
  }

  @Get(':id')
  @ApiOperation({ summary: 'Read one order' })
  @ApiResponse({ status: 200, description: 'The order, if visible to the caller.' })
  @ApiResponse({ status: 401, description: 'Missing or invalid bearer token (problem+json).' })
  @ApiResponse({ status: 403, description: 'Tenant mismatch or missing permission (problem+json).' })
  @ApiResponse({ status: 404, description: 'Order not found in this tenant.' })
  @ApiResponse({ status: 429, description: 'Rate limit exhausted (Retry-After is set).' })
  get(@CurrentPrincipal() principal: Principal, @Param('id') id: string) {
    return this.orders.get(principal, id);
  }

  @Delete(':id')
  @HttpCode(204)
  @RequirePermission('orders:delete')
  @ApiOperation({ summary: 'Delete an order (tenant-admin only)' })
  @ApiResponse({ status: 204, description: 'Deleted.' })
  @ApiResponse({ status: 401, description: 'Missing or invalid bearer token (problem+json).' })
  @ApiResponse({ status: 403, description: 'Tenant mismatch or missing permission (problem+json).' })
  @ApiResponse({ status: 404, description: 'Order not found in this tenant.' })
  @ApiResponse({ status: 429, description: 'Rate limit exhausted (Retry-After is set).' })
  remove(@CurrentPrincipal() principal: Principal, @Param('id') id: string): void {
    this.orders.delete(principal, id);
  }
}
