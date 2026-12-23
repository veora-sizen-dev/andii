import {
  createLocalJWKSet,
  createRemoteJWKSet,
  jwtVerify,
  type JSONWebKeySet,
  type JWTVerifyGetKey,
} from 'jose';
import { principalFromClaims, type Principal, type TokenVerifier } from './auth.types.js';

export interface JoseVerifierOptions {
  readonly issuer: string;
  readonly audience: string;
  readonly jwksUrl?: string;
  readonly jwks?: JSONWebKeySet;
  readonly clockToleranceSeconds?: number;
}

/**
 * Signature, issuer, audience, expiry and not-before are all checked. The
 * algorithm allow-list prevents `alg: none` and HS256/RS256 confusion; a key
 * that arrives as an HMAC secret can never be used to verify an RSA token.
 */
export class JoseTokenVerifier implements TokenVerifier {
  private readonly keySet: JWTVerifyGetKey;

  constructor(private readonly options: JoseVerifierOptions) {
    if (options.jwks) {
      this.keySet = createLocalJWKSet(options.jwks);
    } else if (options.jwksUrl) {
      this.keySet = createRemoteJWKSet(new URL(options.jwksUrl), {
        cooldownDuration: 30_000,
        cacheMaxAge: 10 * 60_000,
        timeoutDuration: 5_000,
      });
    } else {
      throw new Error('JoseTokenVerifier needs jwks or jwksUrl');
    }
  }

  async verify(token: string): Promise<Principal> {
    const { payload } = await jwtVerify(token, this.keySet, {
      issuer: this.options.issuer,
      audience: this.options.audience,
      algorithms: ['RS256', 'RS384', 'RS512', 'ES256', 'ES384'],
      clockTolerance: this.options.clockToleranceSeconds ?? 5,
      requiredClaims: ['sub', 'iss', 'aud', 'exp', 'iat'],
    });
    return principalFromClaims(payload, this.options.audience);
  }
}
