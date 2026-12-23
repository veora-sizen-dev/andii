# Blueprint — Event-driven modular monolith (outbox + queue)

## When to use

- Multiple consumers react to domain changes (email, search, analytics, billing, notifications).
- Work is long-running/retryable and should not block the request.
- You need an audit/replay trail or integration with external systems.
- A single database transaction is not enough to coordinate side effects.

Avoid if the product is simple CRUD with no consumers; an outbox/queue adds operational surface.

## Topology

```text
API ──transaction──▶ PostgreSQL (state + outbox row)
                         │
                    Outbox relay (SKIP LOCKED)
                         │ publish/ack
                         ▼
                    Queue/topic (Redis/SQS/RabbitMQ/Kafka)
                    ├─▶ email consumer
                    ├─▶ search indexer
                    ├─▶ analytics/warehouse
                    └─▶ tenant webhooks (signed)
```

## Event envelope

```json
{
  "id": "evt_01J8Z9K3",
  "type": "order.created",
  "schemaVersion": 1,
  "occurredAt": "2026-12-12T10:00:00Z",
  "tenantId": "tenant-a",
  "aggregateId": "ord_123",
  "traceId": "6f1c2a9e...",
  "data": {"orderId": "ord_123", "amountCents": 700, "currency": "USD"}
}
```

## Outbox rules

- Insert the event in the same transaction as the state change.
- Relay claims with `FOR UPDATE SKIP LOCKED`, publishes, marks published/failed.
- At-least-once; bounded attempts; dead-letter table/topic + alert.
- Payload immutable; schema version for breaking changes.
- Archive/partition old rows; index unpublished rows.
- Do not publish inside the request after commit without an outbox; the process can die between.

## Consumer rules

- Idempotent: dedupe by event ID or natural key; store processed IDs for the retry window.
- Acknowledge only after the side effect commits.
- Retry transient errors with backoff/jitter; DLQ permanent errors.
- Per-tenant concurrency/fairness; avoid one tenant starving others.
- Validate the envelope; reject unknown schema versions to DLQ, do not crash-loop.
- Emit metrics: processed, failed, retried, DLQ, age, lag.

## Ordering

- Key by `aggregateId`; process per aggregate serially.
- Global ordering is expensive; do not require it unless the domain truly needs it.
- Include a per-aggregate sequence if the broker can reorder; reject/retry out-of-order.

## Webhooks

- Sign raw body with HMAC + timestamp; receiver rejects stale/replayed.
- Event ID + idempotency on the receiver.
- Retry with backoff; expose delivery logs; dead-letter.
- SSRF protection for user-configured URLs; egress proxy/allow-list.

## Operations

- Broker HA/persistence; replication factor ≥3 for Kafka; DLQ monitoring.
- Relay replicas safe via `SKIP LOCKED`/consumer groups.
- Backpressure: bounded queues, alert on age not just depth.
- Replay tooling for rebuilding read models/onboarding consumers.
- Schema registry if multiple teams produce/consume.

## Checklist

- [ ] State + outbox in one transaction.
- [ ] Relay idempotent/retrying/DLQ.
- [ ] Event envelope versioned/tenant-scoped.
- [ ] Consumers idempotent and ack-after-commit.
- [ ] Per-tenant fairness/concurrency.
- [ ] Metrics/alerts for lag/age/DLQ.
- [ ] Replay/rebuild runbook.
- [ ] Webhooks signed/replay-protected/SSRF-safe.
