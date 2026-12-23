import {
  CallHandler,
  CanActivate,
  ExecutionContext,
  Injectable,
  NestInterceptor,
} from '@nestjs/common';
import { Reflector } from '@nestjs/core';
import { defer, type Observable } from 'rxjs';
import { ProblemError } from '../common/problem.js';
import { IS_PUBLIC_KEY, type AuthenticatedRequest } from '../auth/auth.decorators.js';
import { TenantContext } from './tenant-context.js';

export const TENANT_HEADER = 'x-tenant-id';
export const TENANT_ID_PATTERN = /^[a-z0-9][a-z0-9-]{2,62}$/;

export type TenantedRequest = AuthenticatedRequest & { tenantId?: string };

/**
 * The tenant header selects a tenant; it never grants one. The authenticated
 * principal must already carry the same tenant claim, so a member of tenant A
 * cannot read tenant B by editing a header.
 */
@Injectable()
export class TenantGuard implements CanActivate {
  constructor(private readonly reflector: Reflector) {}

  canActivate(context: ExecutionContext): boolean {
    const isPublic = this.reflector.getAllAndOverride<boolean>(IS_PUBLIC_KEY, [
      context.getHandler(),
      context.getClass(),
    ]);
    if (isPublic) return true;

    const request = context.switchToHttp().getRequest<TenantedRequest>();
    const header = request.header(TENANT_HEADER)?.trim();
    if (!header) {
      throw new ProblemError(400, 'tenant_required', `The ${TENANT_HEADER} header is required.`);
    }
    if (!TENANT_ID_PATTERN.test(header)) {
      throw new ProblemError(400, 'tenant_invalid', 'Tenant id must match ^[a-z0-9][a-z0-9-]{2,62}$.');
    }

    const principal = request.principal;
    if (!principal) {
      throw new ProblemError(401, 'unauthenticated', 'Authentication must run before tenancy.');
    }
    if (principal.tenantId !== header) {
      throw new ProblemError(403, 'tenant_mismatch', 'The requested tenant does not match the token tenant.');
    }

    request.tenantId = header;
    return true;
  }
}

/**
 * Guards return before Nest subscribes to the handler's Observable. Running the
 * subscription inside `defer` is what keeps AsyncLocalStorage alive for the
 * whole request instead of only for the guard's own synchronous frame.
 */
@Injectable()
export class TenantInterceptor implements NestInterceptor {
  constructor(private readonly tenants: TenantContext) {}

  intercept(context: ExecutionContext, next: CallHandler): Observable<unknown> {
    const request = context.switchToHttp().getRequest<TenantedRequest>();
    const tenantId = request.tenantId;
    if (!tenantId) return next.handle();
    return defer(() => this.tenants.run({ tenantId }, () => next.handle()));
  }
}
