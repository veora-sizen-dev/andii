import { describe, expect, it } from 'vitest';
import { SignJWT } from 'jose';
import { JoseTokenVerifier } from '../src/auth/jose-token.verifier.js';
import { makeKeys, makeToken, TEST_AUDIENCE, TEST_ISSUER } from './helpers.js';

const keys = await makeKeys();
const verifier = new JoseTokenVerifier({
  issuer: TEST_ISSUER,
  audience: TEST_AUDIENCE,
  jwks: keys.jwks,
  clockToleranceSeconds: 0,
});

describe('JoseTokenVerifier', () => {
  it('verifies a valid RS256 token and maps tenant, roles and scopes', async () => {
    const token = await makeToken(keys, { roles: ['member'], scopes: ['orders.read'] });
    const principal = await verifier.verify(token);
    expect(principal).toMatchObject({
      sub: 'user-1',
      tenantId: 'tenant-a',
      roles: ['member'],
      scopes: ['orders.read'],
    });
  });

  it('rejects an expired token', async () => {
    const token = await makeToken(keys, { expiresIn: Math.floor(Date.now() / 1000) - 10 });
    await expect(verifier.verify(token)).rejects.toThrow(/exp/i);
  });

  it('rejects a token from another issuer', async () => {
    const token = await makeToken(keys, { issuer: 'https://attacker.test' });
    await expect(verifier.verify(token)).rejects.toThrow(/issuer|"iss"/i);
  });

  it('rejects a token for another audience', async () => {
    const token = await makeToken(keys, { audience: 'other-api' });
    await expect(verifier.verify(token)).rejects.toThrow(/audience|"aud"/i);
  });

  it('rejects a token without a tenant claim', async () => {
    const token = await makeToken(keys, { claims: { tenant_id: undefined } });
    await expect(verifier.verify(token)).rejects.toThrow(/tenant claim/i);
  });

  it('maps Keycloak realm_access and resource_access roles', async () => {
    const token = await makeToken(keys, {
      claims: {
        roles: undefined,
        realm_access: { roles: ['tenant-admin'] },
        resource_access: { [TEST_AUDIENCE]: { roles: ['auditor'] } },
      },
    });
    const principal = await verifier.verify(token);
    expect(principal.roles).toEqual(expect.arrayContaining(['tenant-admin', 'auditor']));
  });

  it('rejects an alg=none token', async () => {
    const header = Buffer.from(JSON.stringify({ alg: 'none', typ: 'JWT' })).toString('base64url');
    const payload = Buffer.from(
      JSON.stringify({
        sub: 'user-1',
        tenant_id: 'tenant-a',
        iss: TEST_ISSUER,
        aud: TEST_AUDIENCE,
        exp: Math.floor(Date.now() / 1000) + 60,
      }),
    ).toString('base64url');
    await expect(verifier.verify(`${header}.${payload}.`)).rejects.toThrow();
  });

  it('rejects an HS256 token even when signed with the public key material', async () => {
    const secret = new TextEncoder().encode(JSON.stringify(keys.jwks.keys[0]));
    const token = await new SignJWT({ tenant_id: 'tenant-a' })
      .setProtectedHeader({ alg: 'HS256' })
      .setIssuer(TEST_ISSUER)
      .setAudience(TEST_AUDIENCE)
      .setSubject('user-1')
      .setIssuedAt()
      .setExpirationTime('5m')
      .sign(secret);
    await expect(verifier.verify(token)).rejects.toThrow();
  });

  it('rejects a token signed by a different key', async () => {
    const other = await makeKeys('other-key');
    const token = await makeToken(other);
    await expect(verifier.verify(token)).rejects.toThrow();
  });
});
