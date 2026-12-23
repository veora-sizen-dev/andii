export interface BucketResult {
  readonly allowed: boolean;
  readonly limit: number;
  readonly remaining: number;
  readonly resetSeconds: number;
  readonly retryAfterSeconds: number;
}

interface Bucket {
  tokens: number;
  lastRefillMs: number;
}

/**
 * A token bucket is deliberately chosen over a fixed window: it allows a short
 * burst up to `capacity`, then smooths sustained traffic at `refillPerSecond`.
 * The store is an interface-shaped in-memory map; swap it for Redis in a
 * multi-instance deployment without changing the guard.
 */
export class TokenBucketStore {
  private readonly buckets = new Map<string, Bucket>();

  constructor(private readonly maxKeys = 10_000) {}

  consume(
    key: string,
    capacity: number,
    refillPerSecond: number,
    cost = 1,
    nowMs = Date.now(),
  ): BucketResult {
    if (capacity < 1 || refillPerSecond <= 0) throw new Error('Invalid bucket configuration');
    const existing = this.buckets.get(key);
    const bucket: Bucket = existing ?? { tokens: capacity, lastRefillMs: nowMs };

    if (existing) {
      const elapsedSeconds = Math.max(0, nowMs - bucket.lastRefillMs) / 1000;
      bucket.tokens = Math.min(capacity, bucket.tokens + elapsedSeconds * refillPerSecond);
      bucket.lastRefillMs = nowMs;
      // Refresh insertion order so the eviction pass removes the least recently used key.
      this.buckets.delete(key);
    }
    this.buckets.set(key, bucket);

    const allowed = bucket.tokens >= cost;
    if (allowed) bucket.tokens -= cost;

    while (this.buckets.size > this.maxKeys) {
      const oldest = this.buckets.keys().next().value;
      if (oldest === undefined) break;
      this.buckets.delete(oldest);
    }

    const missing = Math.max(0, cost - bucket.tokens);
    const retryAfterSeconds = allowed ? 0 : Math.max(1, Math.ceil(missing / refillPerSecond));
    const resetSeconds = Math.max(0, Math.ceil((capacity - bucket.tokens) / refillPerSecond));

    return {
      allowed,
      limit: capacity,
      remaining: Math.max(0, Math.floor(bucket.tokens)),
      resetSeconds,
      retryAfterSeconds,
    };
  }

  size(): number {
    return this.buckets.size;
  }
}
