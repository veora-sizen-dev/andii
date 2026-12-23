import type { INestApplication } from '@nestjs/common';
import { Test } from '@nestjs/testing';
import { exportJWK, generateKeyPair, SignJWT, type JSONWebKeySet } from 'jose';
import type { Test as SupertestTest } from 'supertest';
import { configureApp } from '../src/app.js';
import { AppModule } from '../src/app.module.js';
import { TOKEN_VERIFIER } from '../src/auth/auth.types.js';
import { JoseTokenVerifier } from '../src/auth/jose-token.verifier.js';
import { APP_CONFIG, type AppConfig } from '../src/config.js';

export const TEST_ISSUER = 'https://issuer.test/realms/saas';
export const TEST_AUDIENCE = 'saas-api';

export const TEST_CONFIG: AppConfig = {
  port: 0,
  issuer: TEST_ISSUER,
  audience: TEST_AUDIENCE,
  jwksUrl: undefined,
  clockToleranceSeconds: 0,
  readRateLimit: { capacity: 1000, refillPerSecond: 1000 },
  writeRateLimit: { capacity: 1000, refillPerSecond: 1000 },
  idempotencyTtlMs: 60_000,
  idempotencyMaxEntries: 1000,
  outboxMaxAttempts: 3,
};

export interface TestKeys {
  readonly privateKey: Awaited<ReturnType<typeof generateKeyPair>>['privateKey'];
  readonly jwks: JSONWebKeySet;
}

export async function makeKeys(kid = 'test-key'): Promise<TestKeys> {
  const { privateKey, publicKey } = await generateKeyPair('RS256');
  const jwk = await exportJWK(publicKey);
  return {
    privateKey,
    jwks: { keys: [{ ...jwk, kid, alg: 'RS256', use: 'sig' }] },
  };
}

export interface TokenOptions {
  readonly sub?: string;
  readonly tenant?: string;
  readonly roles?: string[];
  readonly scopes?: string[];
  readonly issuer?: string;
  readonly audience?: string;
  readonly expiresIn?: string | number;
  readonly claims?: Record<string, unknown>;
}

export async function makeToken(
  keys: TestKeys,
  options: TokenOptions = {},
): Promise<string> {
  const payload: Record<string, unknown> = {
    tenant_id: options.tenant ?? 'tenant-a',
    roles: options.roles ?? ['member'],
    scope: (options.scopes ?? []).join(' '),
    ...options.claims,
  };
  return new SignJWT(payload)
    .setProtectedHeader({ alg: 'RS256', kid: 'test-key' })
    .setIssuer(options.issuer ?? TEST_ISSUER)
    .setAudience(options.audience ?? TEST_AUDIENCE)
    .setSubject(options.sub ?? 'user-1')
    .setIssuedAt()
    .setExpirationTime(options.expiresIn ?? '5m')
    .sign(keys.privateKey);
}

export function auth(
  agent: SupertestTest,
  token: string,
  tenant = 'tenant-a',
): SupertestTest {
  return agent.set('Authorization', `Bearer ${token}`).set('X-Tenant-Id', tenant);
}

export interface TestApp {
  readonly app: INestApplication;
  readonly keys: TestKeys;
  readonly verifier: JoseTokenVerifier;
}

export async function createTestApp(overrides: Partial<AppConfig> = {}): Promise<TestApp> {
  const keys = await makeKeys();
  const verifier = new JoseTokenVerifier({
    issuer: TEST_ISSUER,
    audience: TEST_AUDIENCE,
    jwks: keys.jwks,
    clockToleranceSeconds: 0,
  });
  const config: AppConfig = {
    ...TEST_CONFIG,
    ...overrides,
    readRateLimit: { ...TEST_CONFIG.readRateLimit, ...(overrides.readRateLimit ?? {}) },
    writeRateLimit: { ...TEST_CONFIG.writeRateLimit, ...(overrides.writeRateLimit ?? {}) },
  };
  const moduleRef = await Test.createTestingModule({ imports: [AppModule] })
    .overrideProvider(APP_CONFIG)
    .useValue(config)
    .overrideProvider(TOKEN_VERIFIER)
    .useValue(verifier)
    .compile();
  const app = moduleRef.createNestApplication();
  configureApp(app);
  await app.init();
  return { app, keys, verifier };
}

export async function closeApp(app: INestApplication | undefined): Promise<void> {
  if (app) await app.close();
}
