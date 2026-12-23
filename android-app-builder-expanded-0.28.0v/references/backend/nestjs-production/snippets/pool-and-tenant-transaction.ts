/* Reference contract only; adapt and typecheck with the project's pinned pg version. */
import { Pool, type PoolClient } from 'pg';

export const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  // Derive this from the aggregate database connection budget, not per replica.
  max: Number(process.env.PG_POOL_MAX ?? 10),
  connectionTimeoutMillis: Number(process.env.PG_CONNECT_TIMEOUT_MS ?? 3_000),
  idleTimeoutMillis: Number(process.env.PG_IDLE_TIMEOUT_MS ?? 30_000),
  keepAlive: true,
  application_name: process.env.PG_APPLICATION_NAME ?? 'saas-api',
  ssl: { rejectUnauthorized: true },
});

export interface TrustedTenantContext {
  /** From verified JWT + server-side membership/guard, never the raw header alone. */
  readonly tenantId: string;
  /** Stable subject from the verified token. */
  readonly userId: string;
}

export async function inTenantTransaction<T>(
  context: TrustedTenantContext,
  work: (client: PoolClient) => Promise<T>,
): Promise<T> {
  const client = await pool.connect();
  let transactionOpen = false;
  try {
    await client.query('BEGIN');
    transactionOpen = true;
    // true = transaction-local; values are parameters, not interpolated SQL.
    await client.query("SELECT set_config('app.tenant_id', $1, true)", [context.tenantId]);
    await client.query("SELECT set_config('app.user_id', $1, true)", [context.userId]);
    const result = await work(client); // Never call pool.query inside this callback.
    await client.query('COMMIT');
    transactionOpen = false;
    return result;
  } catch (error) {
    if (transactionOpen) {
      try {
        await client.query('ROLLBACK');
      } catch {
        // Preserve the original failure; pool/client error telemetry records rollback failure.
      }
    }
    throw error;
  } finally {
    client.release();
  }
}

export async function shutdownDatabase(): Promise<void> {
  await pool.end();
}

/*
Operational requirements not represented by this short snippet:
- Validate all env values at bootstrap and fail closed; do not silently disable TLS.
- Configure server-side statement_timeout and idle_in_transaction_session_timeout.
- Budget max connections for all web/worker/relay replicas and reserve admin/failover capacity.
- Keep separate pools/credentials for web, outbox relay, job worker and migrations.
- Use a pinned, supported pg version and test exact PgBouncer mode; no pooler behavior is implied.
- Never accept `TrustedTenantContext` from request JSON. Build it after JWT verification and authz.
- RLS custom GUCs are not unforgeable against arbitrary SQL using this DB role.
*/
