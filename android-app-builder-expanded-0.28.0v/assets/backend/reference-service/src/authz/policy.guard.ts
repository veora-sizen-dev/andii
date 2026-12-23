import { CanActivate, ExecutionContext, Global, Injectable, Module } from '@nestjs/common';
import { Reflector } from '@nestjs/core';
import { IS_PUBLIC_KEY, type AuthenticatedRequest } from '../auth/auth.decorators.js';
import { ProblemError } from '../common/problem.js';
import { PolicyEngine, REQUIRE_PERMISSION_KEY } from './policy-engine.js';

@Injectable()
export class PolicyGuard implements CanActivate {
  constructor(
    private readonly reflector: Reflector,
    private readonly policies: PolicyEngine,
  ) {}

  canActivate(context: ExecutionContext): boolean {
    const isPublic = this.reflector.getAllAndOverride<boolean>(IS_PUBLIC_KEY, [
      context.getHandler(),
      context.getClass(),
    ]);
    if (isPublic) return true;

    const permission = this.reflector.getAllAndOverride<string>(REQUIRE_PERMISSION_KEY, [
      context.getHandler(),
      context.getClass(),
    ]);
    if (!permission) {
      throw new ProblemError(403, 'forbidden', 'No permission policy is declared for this route.');
    }

    const request = context.switchToHttp().getRequest<AuthenticatedRequest>();
    if (!request.principal) throw new Error('PolicyGuard requires JwtAuthGuard to run first');
    this.policies.assert(request.principal, permission);
    return true;
  }
}

@Global()
@Module({
  providers: [PolicyEngine, PolicyGuard],
  exports: [PolicyEngine, PolicyGuard],
})
export class AuthzModule {}
