import { describe, expect, it } from 'vitest';
import { TokenBucketStore } from '../src/rate-limit/token-bucket.js';

describe('TokenBucketStore', () => {
  it('allows a burst up to capacity then refuses', () => {
    const store = new TokenBucketStore();
    const now = 1_000_000;
    expect(store.consume('k', 3, 1, 1, now).allowed).toBe(true);
    expect(store.consume('k', 3, 1, 1, now).allowed).toBe(true);
    expect(store.consume('k', 3, 1, 1, now).allowed).toBe(true);
    const denied = store.consume('k', 3, 1, 1, now);
    expect(denied.allowed).toBe(false);
    expect(denied.remaining).toBe(0);
    expect(denied.retryAfterSeconds).toBe(1);
  });

  it('refills smoothly and caps at capacity', () => {
    const store = new TokenBucketStore();
    const now = 2_000_000;
    store.consume('k', 2, 1, 2, now);
    const afterHalf = store.consume('k', 2, 1, 1, now + 500);
    expect(afterHalf.allowed).toBe(false);
    const afterOne = store.consume('k', 2, 1, 1, now + 1_000);
    expect(afterOne.allowed).toBe(true);
    const capped = store.consume('k', 2, 1, 2, now + 100_000);
    expect(capped.allowed).toBe(true);
    expect(capped.remaining).toBe(0);
  });

  it('isolates keys', () => {
    const store = new TokenBucketStore();
    store.consume('tenant-a:user-1', 1, 1, 1, 0);
    expect(store.consume('tenant-a:user-1', 1, 1, 1, 0).allowed).toBe(false);
    expect(store.consume('tenant-b:user-1', 1, 1, 1, 0).allowed).toBe(true);
  });

  it('evicts least-recently-used keys when bounded', () => {
    const store = new TokenBucketStore(2);
    store.consume('a', 1, 1, 1, 0);
    store.consume('b', 1, 1, 1, 0);
    store.consume('a', 1, 1, 1, 1);
    store.consume('c', 1, 1, 1, 1);
    expect(store.size()).toBe(2);
    expect(store.consume('b', 1, 1, 1, 2).allowed).toBe(true);
  });

  it('rejects invalid configuration', () => {
    const store = new TokenBucketStore();
    expect(() => store.consume('k', 0, 1)).toThrowError(/Invalid bucket configuration/);
    expect(() => store.consume('k', 1, 0)).toThrowError(/Invalid bucket configuration/);
  });
});
