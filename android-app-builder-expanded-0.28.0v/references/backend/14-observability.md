# 14 · Observability: logs, metrics, traces and audit

## Three signals, three jobs

| Signal | Answers | Cost | Retention |
|---|---|---|---|
| Logs | What happened in this request/job? | High volume | Short (7–30 days), longer for audit |
| Metrics | Is the system healthy/trending? | Low per series | Long (months/year) |
| Traces | Where did the latency/error come from? | Medium/high | Short (sampled) |
| Audit events | Who did what, when, to which resource? | Low volume, high value | Years/compliance |

Do not use logs as metrics or metrics as audit. Each has a different schema, retention and access
control.

## Request correlation

- Generate or accept `X-Request-Id`; validate format/length; return it in the response and problem
  body.
- Put it in every log line and propagate it to DB queries (comment/tag), queue messages, outbound
  HTTP headers and traces.
- For background jobs, carry the originating request ID and a job ID; generate a new span.
- Never use the request ID as an authorization token or a secret.

The reference service's `RequestIdMiddleware` does this; problem responses include `traceId`.

## Structured logs

Emit JSON, one line per event:

```json
{
  "ts": "2026-12-12T10:00:00.123Z",
  "level": "info",
  "service": "saas-api",
  "env": "prod",
  "requestId": "e99164d0-b75c-47ef-b28e-6a80675af8d5",
  "tenantHash": "sha256:...",
  "userId": "c9487ad2-...",
  "route": "GET /v1/orders",
  "status": 200,
  "durationMs": 12,
  "msg": "request completed"
}
```

Rules:

- Redact `Authorization`, `Cookie`, `Set-Cookie`, passwords, tokens, client secrets and PII.
- Do not log request bodies by default; if you must, allow-list fields and sample.
- Use stable field names; avoid string interpolation for structured values.
- Hash/low-cardinality tenant identifiers if tenant names are sensitive.
- Log at boundaries (request, dependency call, job) and on state transitions, not every line.
- Include error type/code, not stack traces in production logs (send to an error tracker with a
  correlation ID).

## Metrics

Use the RED method for services and USE for resources:

| Metric | Type | Labels (bounded) |
|---|---|---|
| `http_requests_total` | counter | route, method, status_class |
| `http_request_duration_seconds` | histogram | route, method |
| `http_in_flight_requests` | gauge | route |
| `db_connections_in_use` | gauge | pool |
| `db_query_duration_seconds` | histogram | operation |
| `queue_depth` / `queue_age_seconds` | gauge | queue |
| `outbox_unpublished` / `outbox_dead_letters` | gauge | — |
| `rate_limit_rejections_total` | counter | route, scope |
| `auth_failures_total` | counter | reason |
| `tenant_requests_total` | counter | tenant_tier (not raw tenant ID) |

Avoid unbounded labels (user ID, raw URL, tenant ID). High cardinality kills Prometheus and costs
money. Use exemplars/traces for per-request detail.

### SLOs

Define 2–4 user-centric SLOs, not "CPU < 80%":

- 99.9% of `GET /v1/orders` succeed (non-5xx) within 300 ms over 28 days.
- 99.5% of order creations succeed within 1 s (including idempotent replay).
- 99% of events are published within 5 s of commit.
- Error budget burn alerts at 2%/5% windows.

Alert on symptoms (latency/error budget burn), not every cause. A CPU alert is a diagnostic, not a
user-facing SLO.

## Traces

Use OpenTelemetry instrumentation for HTTP, DB, Redis, queue and outbound HTTP. Propagate W3C
`traceparent`/`tracestate`; sample head-based at 1–10% and tail-sample errors/slow requests if the
backend supports it. Name spans by operation (`GET /v1/orders`, `db.query orders.list`), not by SQL
text. Add tenant hash/user hash as span attributes only if privacy allows; never tokens.

NestJS can use `@opentelemetry/instrumentation-http`, `express`, `pg` and a queue instrumentation.
The reference service does not ship a collector; the blueprint shows where to add it.

## Audit events

Audit is a product/security requirement, separate from debug logs:

```json
{
  "id": "aud_01J8...",
  "occurredAt": "2026-12-12T10:00:00Z",
  "actor": {"type": "user", "id": "c9487ad2-...", "ip": "203.0.113.5"},
  "tenantId": "tenant-a",
  "action": "order.delete",
  "resource": {"type": "order", "id": "ord_123"},
  "outcome": "success",
  "requestId": "e99164d0-...",
  "metadata": {"reason": "customer request"}
}
```

Audit rules:

- Append-only storage with retention/legal hold; restrict who can read/delete.
- Record authentication events, privilege changes, data export/delete, admin actions, billing.
- Do not put secrets or full PII in metadata; reference IDs.
- Make audit writes reliable (same transaction/outbox as the action where possible) and tamper-evident
  (hash chain/WORM bucket) for compliance.
- Provide tenant-facing audit logs if the product promises them; filter by tenant and role.

## Dashboards and alerts

Dashboards:

1. Service overview: RPS, error rate, p50/p95/p99, saturation.
2. Dependencies: DB/cache/queue/IdP latency and errors.
3. Business: signups, logins, orders, payment failures, per-tier.
4. Tenancy: top tenants by traffic/errors (hashed), noisy-neighbor detection.
5. Security: auth failures, rate-limit rejections, admin actions, suspicious IPs.

Alerts:

- SLO burn rate, not raw CPU.
- 5xx spike, dependency timeout spike, queue age/DLQ growth.
- Auth failure anomaly (credential stuffing), rate-limit rejection anomaly.
- Certificate/secret expiry, backup failure, replication lag.
- Each alert links a runbook and an owner; no alert without action.

## Privacy and compliance

- Minimize: hash/pseudonymize IDs where full identity is not needed.
- Retention: delete/aggregate logs per policy; audit retention may be longer.
- Access: least privilege for observability tools; audit queries of sensitive logs.
- Data residency: choose regions/retention per tenant contract.
- Do not send production PII to a third-party tracker without a DPA.

## Anti-patterns

| Anti-pattern | Failure | Fix |
|---|---|---|
| Logging full tokens/bodies | Credential/PII leak | Redaction + allow-list |
| Unbounded metric labels | Cardinality explosion | Bounded labels/traces |
| Alerting on CPU only | Miss user-facing outage | SLO burn alerts |
| No request ID propagation | Cannot correlate | Middleware + context |
| Audit as debug logs | Tampering/no retention | Append-only audit store |
| Sampling everything | Cost/noise | Head/tail sampling |

Next: [15-data-modelling-migrations](15-data-modeling-migrations.md).
