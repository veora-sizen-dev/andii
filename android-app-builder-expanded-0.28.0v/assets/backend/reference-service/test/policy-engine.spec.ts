import { describe, expect, it } from 'vitest';
import type { Principal } from '../src/auth/auth.types.js';
import { PolicyEngine } from '../src/authz/policy-engine.js';

const engine = new PolicyEngine();
const principal = (roles: string[], sub = 'user-1', tenantId = 'tenant-a'): Principal => ({
  sub,
  tenantId,
  roles,
  scopes: [],
  attributes: {},
});

describe('PolicyEngine', () => {
  it('lets a member read their own order', () => {
    expect(engine.can(principal(['member']), 'orders:read', { ownerId: 'user-1', tenantId: 'tenant-a' })).toEqual({
      allowed: true,
      reason: 'owner',
    });
  });

  it('denies a member reading another user order in the same tenant', () => {
    expect(engine.can(principal(['member']), 'orders:read', { ownerId: 'user-2', tenantId: 'tenant-a' })).toEqual({
      allowed: false,
      reason: 'not_owner',
    });
  });

  it('lets a member create an order (no resource yet) but not delete one', () => {
    expect(engine.can(principal(['member']), 'orders:write').allowed).toBe(true);
    expect(engine.can(principal(['member']), 'orders:delete', { ownerId: 'user-1', tenantId: 'tenant-a' })).toEqual({
      allowed: false,
      reason: 'role_missing',
    });
  });

  it('gives tenant-admin tenant-wide read and delete', () => {
    const admin = principal(['tenant-admin']);
    expect(engine.can(admin, 'orders:read', { ownerId: 'user-2', tenantId: 'tenant-a' }).allowed).toBe(true);
    expect(engine.can(admin, 'orders:delete', { ownerId: 'user-2', tenantId: 'tenant-a' }).allowed).toBe(true);
  });

  it('lets an auditor read every order but not write', () => {
    const auditor = principal(['auditor']);
    expect(engine.can(auditor, 'orders:read', { ownerId: 'user-2', tenantId: 'tenant-a' }).allowed).toBe(true);
    expect(engine.can(auditor, 'orders:write').allowed).toBe(false);
  });

  it('keeps billing permissions separate from order permissions', () => {
    const billing = principal(['billing-admin']);
    expect(engine.can(billing, 'billing:write').allowed).toBe(true);
    expect(engine.can(billing, 'orders:read', { ownerId: 'user-1', tenantId: 'tenant-a' }).allowed).toBe(false);
  });

  it('denies even an admin when the resource belongs to another tenant', () => {
    expect(engine.can(principal(['tenant-admin']), 'orders:read', { ownerId: 'user-1', tenantId: 'tenant-b' })).toEqual({
      allowed: false,
      reason: 'tenant_mismatch',
    });
  });

  it('denies an unknown role by default', () => {
    expect(engine.can(principal(['intern']), 'orders:read')).toEqual({ allowed: false, reason: 'role_missing' });
  });

  it('throws a 403 problem error with the denial reason', () => {
    expect(() => engine.assert(principal(['member']), 'orders:delete')).toThrowError(/role_missing/);
  });
});
