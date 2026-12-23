import { createParamDecorator, ExecutionContext, SetMetadata } from '@nestjs/common';
import type { Request } from 'express';
import type { Principal } from './auth.types.js';

export const IS_PUBLIC_KEY = 'isPublic';

/** Explicitly opens a route. Everything else is authenticated by default. */
export const Public = (): MethodDecorator & ClassDecorator => SetMetadata(IS_PUBLIC_KEY, true);

export type AuthenticatedRequest = Request & {
  principal?: Principal;
  traceId?: string;
};

export const CurrentPrincipal = createParamDecorator(
  (_data: unknown, ctx: ExecutionContext): Principal => {
    const request = ctx.switchToHttp().getRequest<AuthenticatedRequest>();
    if (!request.principal) throw new Error('CurrentPrincipal used on an unauthenticated route');
    return request.principal;
  },
);
