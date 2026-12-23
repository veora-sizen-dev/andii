import { ProblemError } from '../common/problem.js';

export interface StoredResponse {
  readonly status: number;
  readonly body: unknown;
}

export interface IdempotentResult extends StoredResponse {
  readonly replayed: boolean;
}

interface Entry extends StoredResponse {
  readonly requestHash: string;
  readonly expiresAtMs: number;
}

interface InFlight {
  readonly requestHash: string;
  readonly promise: Promise<StoredResponse>;
}

/**
 * Idempotency is a correctness feature, not a cache. The store keeps the first
 * response for a key, rejects a second payload under the same key, and shares
 * one in-flight promise so two concurrent retries cannot both create an order.
 */
export class IdempotencyStore {
  private readonly entries = new Map<string, Entry>();
  private readonly inFlight = new Map<string, InFlight>();
  private readonly ttlMs: number;
  private readonly maxEntries: number;

  constructor(
    ttlMs = 24 * 60 * 60 * 1000,
    maxEntries = 10_000,
  ) {
    this.ttlMs = ttlMs;
    this.maxEntries = maxEntries;
  }

  async execute(
    key: string,
    requestHash: string,
    handler: () => Promise<StoredResponse>,
    nowMs = Date.now(),
  ): Promise<IdempotentResult> {
    const existing = this.entries.get(key);
    if (existing) {
      if (existing.expiresAtMs <= nowMs) this.entries.delete(key);
      else if (existing.requestHash !== requestHash) {
        throw new ProblemError(409, 'idempotency_conflict', 'This Idempotency-Key was used with a different request.');
      } else {
        return { status: existing.status, body: existing.body, replayed: true };
      }
    }

    const pending = this.inFlight.get(key);
    if (pending) {
      if (pending.requestHash !== requestHash) {
        throw new ProblemError(409, 'idempotency_conflict', 'This Idempotency-Key is in use with a different request.');
      }
      const result = await pending.promise;
      return { ...result, replayed: true };
    }

    const promise = handler();
    this.inFlight.set(key, { requestHash, promise });
    try {
      const result = await promise;
      this.entries.set(key, { ...result, requestHash, expiresAtMs: nowMs + this.ttlMs });
      this.evict(nowMs);
      return { ...result, replayed: false };
    } finally {
      this.inFlight.delete(key);
    }
  }

  size(): number {
    return this.entries.size;
  }

  private evict(nowMs: number): void {
    for (const [key, entry] of this.entries) {
      if (entry.expiresAtMs <= nowMs) this.entries.delete(key);
    }
    while (this.entries.size > this.maxEntries) {
      const oldest = this.entries.keys().next().value;
      if (oldest === undefined) break;
      this.entries.delete(oldest);
    }
  }
}
