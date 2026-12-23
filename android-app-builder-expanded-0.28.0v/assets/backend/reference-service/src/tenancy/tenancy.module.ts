import { Global, Module } from '@nestjs/common';
import { TenantContext } from './tenant-context.js';
import { TenantGuard, TenantInterceptor } from './tenant.guard.js';

@Global()
@Module({
  providers: [TenantContext, TenantGuard, TenantInterceptor],
  exports: [TenantContext, TenantGuard, TenantInterceptor],
})
export class TenancyModule {}
