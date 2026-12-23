# 08 · Serverless functions: glue, not the whole backend

## What functions are good for

Functions are best at short, event-driven, stateless work:

- Webhooks from payment/identity/email providers.
- Image/thumbnail/PDF processing after an upload.
- Scheduled cleanup, reminders and report generation.
- A small integration adapter between two systems.
- A custom endpoint that needs one privileged operation the BaaS does not expose.

They are a poor fit for long-running workflows, high-throughput APIs, stateful sessions, heavy
relational reporting, or anything that needs a warm in-memory cache and predictable p99. A function
platform's cold start, execution limit and per-invocation pricing become architecture constraints.

## Appwrite Functions

Appwrite Functions run in Open Runtimes containers, are triggered by events, schedules or HTTP, and
support multiple runtimes. The worker code (`src/Appwrite/Platform/Modules/Functions/Workers/Jobs.php`)
shows the operational model:

- Build and deployment lifecycle with build logs and artifacts.
- Execution via the open-runtimes jobs service.
- Callbacks are at-least-once; duplicate events are deduplicated under a per-deployment lock.
- Logs are streamed; outcome and runtime arrival are tracked.
- Webhooks and event-triggered functions are supported.

Patterns to copy:

- Treat every invocation as at-least-once; use an idempotency key from the event, not the invocation
  ID alone.
- Keep functions small; put shared logic in a library/package, not copy-pasted across functions.
- Set memory/time limits deliberately; a function that needs 2 GB or 15 minutes is a service.
- Store secrets in the platform's secret store, never in the function bundle or logs.
- Return quickly and offload long work to a queue/worker with a job record.

Limits to plan around: cold starts, runtime version support, package size, network egress, local
filesystem ephemerality, execution timeout and concurrency quotas. The exact numbers depend on the
plan/version; check the current docs rather than hard-coding them.

## Supabase Edge Functions

Edge Functions run on Deno at the edge. `verify_jwt` is enabled by default: a request without a valid
JWT is rejected with 401 before user code runs. The docs also describe the `apikey` header and the
cases where you disable JWT verification (webhooks, service-to-service calls) and must implement your
own signature check.

Patterns:

- Keep `verify_jwt` on for user-facing functions; disable it only for a webhook endpoint with a
  verified signature and replay protection.
- Use the service-role key only inside the function; never ship it to Android.
- Use a database transaction/RPC for multi-step writes; a function is not a transaction boundary.
- Set `Deno` permissions/import maps explicitly; pin dependencies.
- Log structured JSON with request ID and tenant; do not log tokens.
- For long work, enqueue a database job and return `202`; let a worker/cron process it.

Limits: cold starts, CPU time, memory, bundle size, outbound network and regional availability. Edge
functions are not a replacement for a queue or a durable workflow engine.

## NestJS workers and scheduled jobs

When you own the backend, a worker is often simpler than a function platform:

```ts
@Injectable()
export class OutboxRelay {
  @Interval(1000)
  async tick() {
    const batch = await this.outbox.claimBatch(50);
    for (const event of batch) {
      try {
        await this.bus.publish(event);
        await this.outbox.markPublished(event.id);
      } catch (error) {
        await this.outbox.markFailed(event.id, error);
      }
    }
  }
}
```

Use `@nestjs/schedule` for cron/interval jobs, BullMQ/Redis or a cloud queue for durable work, and a
separate worker deployment so API latency is not coupled to batch jobs. Workers need:

- Graceful shutdown: stop claiming, finish in-flight work, release locks.
- Visibility timeout/heartbeat for long jobs.
- Bounded retries with exponential backoff and a dead-letter queue.
- Idempotency keys and dedupe storage.
- Per-tenant concurrency limits to avoid one tenant starving others.
- Metrics: queue depth, age, failures, processing time.

## Security checklist for any function

| Control | Why |
|---|---|
| Verify the caller (JWT, HMAC signature, mTLS) | Functions are public HTTP endpoints by default |
| Authorize the action, not just the caller | A valid user may not be allowed to trigger it |
| Validate and bound the payload | Prevent memory/CPU exhaustion and injection |
| Use parameterized queries | Function runtime does not make SQL safe |
| Store secrets in a secret manager | Bundles and env vars can leak in logs/snapshots |
| Restrict egress if possible | SSRF and data exfiltration |
| Set timeout/memory/concurrency | Noisy neighbor and cost control |
| Log request ID, tenant, outcome; redact tokens/PII | Debuggability without leaking |
| Make side effects idempotent | At-least-once triggers and retries |
| Return a stable error shape | Clients can branch; no stack traces |

## When to promote a function to a service

Promote when any of these is true:

- p95 execution regularly exceeds the platform limit or cold starts dominate latency.
- The function needs a warm cache, persistent connections or a large dependency tree.
- It owns domain state and business rules that other functions/services call.
- It needs more than one replica, concurrency control or a dedicated queue.
- You need end-to-end tracing, custom networking or a language/runtime the platform does not support.

The promotion path should be boring: keep the function as an adapter, move the logic into a library,
then call the library from a NestJS service/worker. Do not rewrite the logic in a different language
just because the runtime changed.

Next: [09-storage](09-storage.md).
