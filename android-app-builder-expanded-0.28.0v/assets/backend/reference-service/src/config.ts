export interface AppConfig {
  readonly port: number;
  readonly issuer: string;
  readonly audience: string;
  readonly jwksUrl?: string;
  readonly jwksJson?: string;
  readonly clockToleranceSeconds: number;
  readonly readRateLimit: { capacity: number; refillPerSecond: number };
  readonly writeRateLimit: { capacity: number; refillPerSecond: number };
  readonly idempotencyTtlMs: number;
  readonly idempotencyMaxEntries: number;
  readonly outboxMaxAttempts: number;
}

export const APP_CONFIG = Symbol('APP_CONFIG');

function int(value: string | undefined, fallback: number): number {
  const parsed = Number(value);
  return Number.isFinite(parsed) && parsed >= 0 ? parsed : fallback;
}

/**
 * Configuration is read once at boot. Missing identity configuration fails fast:
 * a service that silently accepts unsigned tokens is worse than one that refuses
 * to start.
 */
export function loadConfig(env: NodeJS.ProcessEnv = process.env): AppConfig {
  const issuer = env.OIDC_ISSUER ?? 'http://localhost:8081/realms/saas-reference';
  const audience = env.OIDC_AUDIENCE ?? 'saas-api';
  const jwksUrl = env.OIDC_JWKS_URL ?? `${issuer}/protocol/openid-connect/certs`;
  const jwksJson = env.OIDC_JWKS_JSON;

  if (!jwksJson && !jwksUrl) {
    throw new Error('OIDC_JWKS_URL or OIDC_JWKS_JSON is required');
  }

  return {
    port: int(env.PORT, 3000),
    issuer,
    audience,
    jwksUrl,
    jwksJson,
    clockToleranceSeconds: int(env.OIDC_CLOCK_TOLERANCE_SECONDS, 5),
    readRateLimit: {
      capacity: int(env.RATE_LIMIT_READ_CAPACITY, 60),
      refillPerSecond: Number(env.RATE_LIMIT_READ_REFILL ?? 1),
    },
    writeRateLimit: {
      capacity: int(env.RATE_LIMIT_WRITE_CAPACITY, 20),
      refillPerSecond: Number(env.RATE_LIMIT_WRITE_REFILL ?? 0.5),
    },
    idempotencyTtlMs: int(env.IDEMPOTENCY_TTL_MS, 24 * 60 * 60 * 1000),
    idempotencyMaxEntries: int(env.IDEMPOTENCY_MAX_ENTRIES, 10_000),
    outboxMaxAttempts: int(env.OUTBOX_MAX_ATTEMPTS, 5),
  };
}
