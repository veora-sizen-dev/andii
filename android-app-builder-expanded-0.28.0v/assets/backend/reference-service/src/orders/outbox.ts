import { randomUUID } from 'node:crypto';

export interface OutboxEvent {
  readonly id: string;
  readonly tenantId: string;
  readonly type: string;
  readonly payload: unknown;
  readonly occurredAt: string;
  attempts: number;
}

export interface OutboxStats {
  readonly pending: number;
  readonly published: number;
  readonly deadLetters: number;
}

type Handler = (event: OutboxEvent) => Promise<void> | void;

/**
 * In-memory stand-in for the real pattern: the order row and the outbox row are
 * written in one database transaction, and a relay publishes after commit with
 * at-least-once delivery. Consumers must deduplicate on `event.id`; this relay
 * also keeps a published set so a retry does not call a handler twice.
 */
export class Outbox {
  private readonly pending: OutboxEvent[] = [];
  private readonly published = new Set<string>();
  private readonly deadLetters: OutboxEvent[] = [];
  private readonly handlers = new Map<string, Handler[]>();
  private readonly maxAttempts: number;

  constructor(maxAttempts = 5) {
    this.maxAttempts = maxAttempts;
  }

  add(tenantId: string, type: string, payload: unknown): OutboxEvent {
    const event: OutboxEvent = {
      id: randomUUID(),
      tenantId,
      type,
      payload,
      occurredAt: new Date().toISOString(),
      attempts: 0,
    };
    this.pending.push(event);
    return event;
  }

  on(type: string, handler: Handler): void {
    const handlers = this.handlers.get(type) ?? [];
    handlers.push(handler);
    this.handlers.set(type, handlers);
  }

  async relay(): Promise<{ published: number; failed: number }> {
    let published = 0;
    let failed = 0;
    for (const event of [...this.pending]) {
      if (this.published.has(event.id)) {
        this.remove(event.id);
        continue;
      }
      try {
        for (const handler of this.handlers.get(event.type) ?? []) await handler(event);
        this.published.add(event.id);
        this.remove(event.id);
        published += 1;
      } catch {
        event.attempts += 1;
        failed += 1;
        if (event.attempts >= this.maxAttempts) {
          this.deadLetters.push(event);
          this.remove(event.id);
        }
      }
    }
    return { published, failed };
  }

  stats(): OutboxStats {
    return {
      pending: this.pending.length,
      published: this.published.size,
      deadLetters: this.deadLetters.length,
    };
  }

  private remove(id: string): void {
    const index = this.pending.findIndex((event) => event.id === id);
    if (index >= 0) this.pending.splice(index, 1);
  }
}
