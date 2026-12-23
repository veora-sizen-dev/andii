import { Injectable } from '@nestjs/common';
import { AsyncLocalStorage } from 'node:async_hooks';

export interface TenantState {
  readonly tenantId: string;
}

/**
 * The tenant is carried in request-scoped async context, not in a module-level
 * variable and not in a default argument. A repository that forgets to ask for
 * a tenant therefore fails closed instead of reading the previous tenant's data.
 */
@Injectable()
export class TenantContext {
  private readonly storage = new AsyncLocalStorage<TenantState>();

  run<T>(state: TenantState, callback: () => T): T {
    return this.storage.run(state, callback);
  }

  current(): TenantState | undefined {
    return this.storage.getStore();
  }

  require(): TenantState {
    const state = this.storage.getStore();
    if (!state) throw new Error('No tenant in scope: resolve tenancy before calling the repository');
    return state;
  }
}
