import { Module } from '@nestjs/common';
import { APP_FILTER, APP_GUARD, APP_INTERCEPTOR } from '@nestjs/core';
import { AuthModule } from './auth/auth.module.js';
import { JwtAuthGuard } from './auth/jwt-auth.guard.js';
import { AuthzModule } from './authz/policy.guard.js';
import { PolicyGuard } from './authz/policy.guard.js';
import { AppConfigModule } from './common/config.module.js';
import { ProblemDetailsFilter } from './common/problem.js';
import { HealthModule } from './health/health.module.js';
import { IdempotencyInterceptor, IdempotencyModule } from './idempotency/idempotency.interceptor.js';
import { OrdersModule } from './orders/orders.module.js';
import { IpRateLimitGuard, RateLimitModule, SubjectRateLimitGuard } from './rate-limit/rate-limit.guard.js';
import { TenancyModule } from './tenancy/tenancy.module.js';
import { TenantGuard, TenantInterceptor } from './tenancy/tenant.guard.js';

/**
 * Guard order is a security contract:
 *   1. per-IP budget (before any parsing or token work)
 *   2. authenticate the token
 *   3. bind the tenant and prove the token tenant matches
 *   4. authorize the coarse permission
 *   5. charge the per-subject budget
 * Reordering 2 and 3 would let an unauthenticated caller probe tenant ids.
 */
@Module({
  imports: [
    AppConfigModule,
    TenancyModule,
    AuthModule,
    AuthzModule,
    RateLimitModule,
    IdempotencyModule,
    OrdersModule,
    HealthModule,
  ],
  providers: [
    { provide: APP_GUARD, useClass: IpRateLimitGuard },
    { provide: APP_GUARD, useClass: JwtAuthGuard },
    { provide: APP_GUARD, useClass: TenantGuard },
    { provide: APP_GUARD, useClass: PolicyGuard },
    { provide: APP_GUARD, useClass: SubjectRateLimitGuard },
    { provide: APP_INTERCEPTOR, useClass: TenantInterceptor },
    { provide: APP_INTERCEPTOR, useClass: IdempotencyInterceptor },
    { provide: APP_FILTER, useClass: ProblemDetailsFilter },
  ],
})
export class AppModule {}
