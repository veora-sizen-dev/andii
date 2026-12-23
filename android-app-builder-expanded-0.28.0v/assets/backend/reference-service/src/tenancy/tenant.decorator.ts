import { createParamDecorator, ExecutionContext } from '@nestjs/common';
import type { TenantedRequest } from './tenant.guard.js';

export const CurrentTenant = createParamDecorator(
  (_data: unknown, ctx: ExecutionContext): string => {
    const request = ctx.switchToHttp().getRequest<TenantedRequest>();
    if (!request.tenantId) throw new Error('CurrentTenant used on a route without TenantGuard');
    return request.tenantId;
  },
);
