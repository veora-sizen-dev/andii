import { Injectable, SetMetadata } from '@nestjs/common';
import type { Principal } from '../auth/auth.types.js';
import { ProblemError } from '../common/problem.js';

export interface ResourceAttributes {
  readonly ownerId?: string;
  readonly tenantId?: string;
  readonly status?: string;
}

export interface PolicyDecision {
  readonly allowed: boolean;
  readonly reason: string;
}

export const REQUIRE_PERMISSION_KEY = 'require_permission';

/** Declares the coarse permission a route needs. Resource-level checks stay in the service. */
export const RequirePermission = (permission: string): MethodDecorator & ClassDecorator =>
  SetMetadata(REQUIRE_PERMISSION_KEY, permission);

const ROLE_PERMISSIONS: Record<string, ReadonlySet<string>> = {
  'tenant-admin': new Set(['*']),
  member: new Set(['orders:read', 'orders:write']),
  auditor: new Set(['orders:read']),
  'billing-admin': new Set(['billing:read', 'billing:write']),
};

/**
 * Default deny, role grant, then attribute check. The order matters: an ABAC
 * rule can narrow a role grant but can never widen a permission the role does
 * not hold.
 */
@Injectable()
export class PolicyEngine {
  can(principal: Principal, permission: string, resource?: ResourceAttributes): PolicyDecision {
    const granted = principal.roles.some((role) => ROLE_PERMISSIONS[role]?.has('*') || ROLE_PERMISSIONS[role]?.has(permission));
    if (!granted) return { allowed: false, reason: 'role_missing' };

    if (resource?.tenantId && resource.tenantId !== principal.tenantId) {
      return { allowed: false, reason: 'tenant_mismatch' };
    }

    if (permission === 'orders:read' || permission === 'orders:write') {
      if (!resource) return { allowed: true, reason: 'role_grant' };
      if (resource.ownerId === principal.sub) return { allowed: true, reason: 'owner' };
      if (principal.roles.includes('tenant-admin') || principal.roles.includes('auditor')) {
        return { allowed: true, reason: 'tenant_wide_role' };
      }
      return { allowed: false, reason: 'not_owner' };
    }

    return { allowed: true, reason: 'role_grant' };
  }

  assert(principal: Principal, permission: string, resource?: ResourceAttributes): void {
    const decision = this.can(principal, permission, resource);
    if (!decision.allowed) {
      throw new ProblemError(
        403,
        'forbidden',
        `Permission ${permission} denied (${decision.reason}).`,
      );
    }
  }
}
