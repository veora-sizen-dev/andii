import {
  CanActivate,
  ExecutionContext,
  Inject,
  Injectable,
  Module,
} from '@nestjs/common';
import { Reflector } from '@nestjs/core';
import type { Request, Response } from 'express';
import { APP_CONFIG, type AppConfig } from '../config.js';
import { IS_PUBLIC_KEY, type AuthenticatedRequest } from '../auth/auth.decorators.js';
import { ProblemError } from '../common/problem.js';
import type { TenantedRequest } from '../tenancy/tenant.guard.js';
import { TokenBucketStore } from './token-bucket.js';

function routeKey(request: Request): string {
  const route = (request as Request & { route?: { path?: string } }).route;
  return `${request.method} ${route?.path ?? request.path}`;
}

function applyHeaders(response: Response, result: ReturnType<TokenBucketStore['consume']>): void {
  response.setHeader('X-RateLimit-Limit', String(result.limit));
  response.setHeader('X-RateLimit-Remaining', String(result.remaining));
  response.setHeader('X-RateLimit-Reset', String(result.resetSeconds));
}

/** Coarse per-IP protection that also covers unauthenticated routes. */
@Injectable()
export class IpRateLimitGuard implements CanActivate {
  constructor(
    private readonly store: TokenBucketStore,
    @Inject(APP_CONFIG) private readonly config: AppConfig,
  ) {}

  canActivate(context: ExecutionContext): boolean {
    const request = context.switchToHttp().getRequest<Request>();
    const response = context.switchToHttp().getResponse<Response>();
    const ip = request.ip || request.socket.remoteAddress || 'unknown';
    const result = this.store.consume(`ip:${ip}:${routeKey(request)}`, 120, 2);
    applyHeaders(response, result);
    if (!result.allowed) {
      response.setHeader('Retry-After', String(result.retryAfterSeconds));
      throw new ProblemError(429, 'rate_limited', 'Too many requests from this address.');
    }
    return true;
  }
}

/** Per-tenant, per-subject, per-route limit; reads and writes have separate budgets. */
@Injectable()
export class SubjectRateLimitGuard implements CanActivate {
  constructor(
    private readonly store: TokenBucketStore,
    private readonly reflector: Reflector,
    @Inject(APP_CONFIG) private readonly config: AppConfig,
  ) {}

  canActivate(context: ExecutionContext): boolean {
    const isPublic = this.reflector.getAllAndOverride<boolean>(IS_PUBLIC_KEY, [
      context.getHandler(),
      context.getClass(),
    ]);
    if (isPublic) return true;

    const request = context.switchToHttp().getRequest<TenantedRequest>();
    const response = context.switchToHttp().getResponse<Response>();
    const principal = request.principal;
    if (!principal || !request.tenantId) throw new Error('Rate limit guard requires auth and tenancy');

    const write = !['GET', 'HEAD', 'OPTIONS'].includes(request.method);
    const budget = write ? this.config.writeRateLimit : this.config.readRateLimit;
    const key = `sub:${request.tenantId}:${principal.sub}:${routeKey(request)}`;
    const result = this.store.consume(key, budget.capacity, budget.refillPerSecond);
    applyHeaders(response, result);
    if (!result.allowed) {
      response.setHeader('Retry-After', String(result.retryAfterSeconds));
      throw new ProblemError(429, 'rate_limited', 'Request budget exhausted for this route.');
    }
    return true;
  }
}

@Module({
  providers: [
    { provide: TokenBucketStore, useFactory: () => new TokenBucketStore(10_000) },
    IpRateLimitGuard,
    SubjectRateLimitGuard,
  ],
  exports: [TokenBucketStore, IpRateLimitGuard, SubjectRateLimitGuard],
})
export class RateLimitModule {}
