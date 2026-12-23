import type { JWTPayload } from 'jose';
import { UnauthorizedException } from '@nestjs/common';

export interface Principal {
  readonly sub: string;
  readonly tenantId: string;
  readonly roles: readonly string[];
  readonly scopes: readonly string[];
  readonly attributes: Readonly<Record<string, string>>;
}

export const TOKEN_VERIFIER = Symbol('TOKEN_VERIFIER');

export interface TokenVerifier {
  verify(token: string): Promise<Principal>;
}

function stringArray(value: unknown): string[] {
  if (Array.isArray(value)) return value.filter((item): item is string => typeof item === 'string');
  if (typeof value === 'string') return value.split(/\s+/).filter(Boolean);
  return [];
}

function nestedRoles(payload: JWTPayload, audience: string): string[] {
  const realm = payload.realm_access as { roles?: unknown } | undefined;
  const resource = payload.resource_access as Record<string, { roles?: unknown }> | undefined;
  return [...stringArray(realm?.roles), ...stringArray(resource?.[audience]?.roles)];
}

/**
 * Keycloak puts realm roles in `realm_access.roles`, client roles in
 * `resource_access.<client>.roles`, and scopes in `scope`. Other IdPs use
 * `roles`/`scp`. Mapping all four shapes here keeps the guards independent of
 * the identity vendor.
 */
export function principalFromClaims(payload: JWTPayload, audience: string): Principal {
  const sub = typeof payload.sub === 'string' ? payload.sub : '';
  if (!sub) throw new UnauthorizedException({ code: 'invalid_token', message: 'Token has no subject' });

  const tenantId =
    (typeof payload.tenant_id === 'string' && payload.tenant_id) ||
    (typeof payload.tenant === 'string' && payload.tenant) ||
    (typeof payload.org_id === 'string' && payload.org_id) ||
    '';
  if (!tenantId) {
    throw new UnauthorizedException({ code: 'tenant_claim_missing', message: 'Token has no tenant claim' });
  }

  const roles = [...new Set([...stringArray(payload.roles), ...nestedRoles(payload, audience)])];
  const scopes = [...new Set([...stringArray(payload.scope), ...stringArray(payload.scp)])];

  const rawAttributes = payload.attributes;
  const attributes: Record<string, string> = {};
  if (rawAttributes && typeof rawAttributes === 'object' && !Array.isArray(rawAttributes)) {
    for (const [key, value] of Object.entries(rawAttributes)) {
      if (typeof value === 'string') attributes[key] = value;
    }
  }
  if (typeof payload.email === 'string') attributes.email = payload.email;

  return { sub, tenantId, roles, scopes, attributes };
}
