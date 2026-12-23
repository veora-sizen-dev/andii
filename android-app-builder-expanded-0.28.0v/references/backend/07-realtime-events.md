# 07 · Realtime and events: push the change, not the database

## Choose the transport by the interaction

| Transport | Direction | Best for | Cost/complexity | Android support |
|---|---|---|---|---|
| Polling | Client → server | Infrequent updates, simple cacheable reads | Low; latency and wasted requests | Trivial |
| SSE | Server → client | One-way feeds, notifications, progress | Low; HTTP/2 friendly; no client → server channel | OkHttp/SSE libraries |
| WebSocket | Bidirectional | Chat, presence, collaborative editing, low-latency commands | Higher; connection state, auth refresh, fan-out | OkHttp WebSocket |
| Webhooks | Server → server | Integrating external systems | Medium; signing, retries, SSRF | n/a |
| Queue/topic | Service → service | Durable async work | Medium; broker operations | n/a |

Do not use WebSockets for CRUD that changes once a minute; polling with ETag is cheaper and easier to
debug. Do not use polling for chat/presence; the latency and battery cost are visible to users.

## Authenticating a realtime connection

A WebSocket handshake is an HTTP request. Authenticate it before upgrading:

1. Accept the token via the `Authorization` header (preferred) or a short-lived, single-use ticket
   fetched over HTTPS. Do not put long-lived tokens in query strings; they end up in proxy logs.
2. Validate signature/issuer/audience/expiry exactly as for REST.
3. Bind the connection to `(sub, tenant_id, connection_id)`.
4. Authorize each channel/topic **again** on subscribe; a valid connection is not permission to read
   every tenant's events.
5. On token expiry, close or require a re-auth message; do not silently keep an expired session.

For Android, OkHttp WebSocket supports headers, ping/pong and graceful close. Treat the socket as a
cache of server state, not the source of truth: on reconnect, fetch a snapshot and then apply
events after the snapshot cursor. This avoids gaps and duplicates.

## Supabase Realtime

Supabase Realtime reads the Postgres WAL through a publication and broadcasts JSON changes over
WebSockets. Authorization is enforced by RLS on `realtime.messages` for private channels: the policy
query runs in a read-only transaction and is rolled back, and the realtime schema is locked down.
Architecture details are in the Supabase docs (`realtime/architecture.mdx`,
`realtime/authorization.mdx`).

Practical rules:

- Use private channels for anything tenant-specific; public channels are for genuinely public data.
- Write RLS policies on `realtime.messages` that check the tenant and membership, not just "logged
  in".
- Broadcast only the fields the client needs; do not stream full rows with PII.
- Treat `postgres_changes` as at-least-once and potentially out of order; reconcile with a snapshot
  and a version/cursor.
- Realtime is not a durable event log. If a client is offline, it must fetch missed state via REST.
- Watch connection limits and fan-out; a table with a million subscribers is not a chat room.

## Appwrite Realtime

Appwrite's realtime server uses Swoole and a PubSub pool. The `Authentication` message handler decodes
the session token, binds the connection to a project, and purges the connection cache on auth changes
(`src/Appwrite/Realtime/Message/Handlers/Authentication.php`). Channels are project-scoped, and
resource permissions determine what a subscriber may receive.

Patterns to copy:

- Authenticate the socket explicitly, not just at handshake.
- Scope connections to a project/tenant and re-check permissions on subscribe.
- Invalidate cached authorization when membership/permission changes.
- Keep message handlers small and typed (`Authentication`, `Ping`, `Presence`, `Subscribe`,
  `Unsubscribe`).

Limits: Appwrite realtime is optimized for its document/permission model. Complex relational change
feeds, server-side filtering across collections or replayable event logs are not its primary design.
If you need those, put an outbox/queue behind your own service.

## NestJS WebSocket gateways

NestJS wraps Socket.IO (default) or `ws`. A gateway is a controller for socket messages:

```ts
@WebSocketGateway({ namespace: '/orders' })
export class OrdersGateway {
  @SubscribeMessage('subscribe')
  async subscribe(@ConnectedSocket() client: Socket, @MessageBody() body: { tenantId: string }) {
    // validate, compare with the authenticated socket principal, join room
    await client.join(`tenant:${body.tenantId}`);
  }

  @SubscribeMessage('ping')
  ping() { return { event: 'pong', data: Date.now() }; }
}
```

The official sample `sample/02-gateways` demonstrates `@WebSocketGateway`, `@SubscribeMessage`,
`@MessageBody` and `@WebSocketServer`; the Redis adapter sample shows how to fan out across replicas.
For multiple API replicas, use the Redis adapter (or a NATS/Redis-backed pub/sub) so a message
published on one node reaches sockets on another. Without it, users on different replicas see
different states.

Production concerns:

- Authenticate during the handshake middleware; attach the principal to the socket.
- Authorize room joins against tenant/membership, not a client-supplied room name.
- Rate-limit messages per socket and per tenant; a chatty client can exhaust the event loop.
- Set `maxHttpBufferSize`, ping/pong timeouts and per-message size limits.
- Backpressure: drop/coalesce slow consumers, close sockets that cannot keep up, and monitor queue
  depth.
- Graceful shutdown: stop accepting new connections, notify clients, close after a drain window.
- Sticky sessions are not required for pure WebSocket, but Socket.IO long-polling fallback needs
  them; prefer WebSocket-only in mobile.

## Event contract

Every domain event should be self-describing and versioned:

```json
{
  "id": "evt_01J8Z9K3",
  "type": "order.created",
  "schemaVersion": 1,
  "occurredAt": "2026-12-12T10:00:00Z",
  "tenantId": "tenant-a",
  "aggregateId": "ord_123",
  "traceId": "6f1c2a9e...",
  "data": {
    "orderId": "ord_123",
    "amountCents": 700,
    "currency": "USD"
  }
}
```

Rules:

- `id` is globally unique and stable across retries.
- `type` is a stable string, not a class name; changing it is a breaking change.
- `schemaVersion` increments on incompatible changes; consumers can support N and N-1.
- `tenantId` is mandatory; a consumer must not infer it from the payload.
- `data` contains only what consumers need; no secrets, tokens or full PII rows.
- `occurredAt` is the domain time; `publishedAt` (if present) is the relay time.
- Include `traceId`/`correlationId` for cross-service debugging.

## Delivery semantics

| Guarantee | How | Consequence |
|---|---|---|
| At-most-once | Publish and forget | Events can be lost; rarely acceptable |
| At-least-once | Outbox + retry + ack after processing | Duplicates; consumers must be idempotent |
| Exactly-once | Effectively once via idempotent consumer + dedupe store | Still at-least-once transport; claim only the effect |

The reference outbox is at-least-once with bounded attempts and dead letters. Consumers store
processed event IDs with a TTL at least as long as the retry window, or use a natural idempotency key
(`orderId` + state transition). Do not use "exactly-once" as a marketing phrase unless you can explain
the dedupe boundary.

Ordering: global ordering is expensive and usually unnecessary. Key by `aggregateId` so events for
one order are processed in order; accept interleaving across aggregates. If the broker gives no
ordering, include a per-aggregate sequence number and reject/retry out-of-order deliveries.

Replay: keep events long enough to rebuild a read model or onboard a consumer. A compacted topic or
an event store is different from a transient queue; choose deliberately.

## Android realtime client

- Connect only while the relevant screen is in the foreground (or use a foreground service for
  genuine background needs); respect Doze/App Standby.
- Authenticate with a short-lived ticket/token; refresh before expiry and reconnect on 401.
- Exponential backoff with jitter; cap attempts; surface "reconnecting" state.
- On reconnect, fetch a snapshot via REST and then subscribe from a cursor; do not assume no messages
  were missed.
- Deduplicate by event ID; apply events idempotently to the local cache.
- Handle lifecycle: close on `onStop`, reopen on `onStart` if needed; avoid leaking sockets.
- Test on poor networks, airplane mode, clock skew and server restart.

## Anti-patterns

| Anti-pattern | Failure | Fix |
|---|---|---|
| Token in WebSocket query string | Leaks in logs/proxies | Header or short-lived ticket |
| Authorize only at handshake | User keeps access after removal | Re-check on subscribe and periodically |
| Broadcast full rows | PII leakage, bandwidth | Project fields per channel |
| No reconnect snapshot | Missed events | Snapshot + cursor |
| In-memory pub/sub with multiple replicas | Users see stale state | Redis/NATS adapter |
| Unbounded per-socket queue | Memory blowup | Bounded queue + drop/close |
| Realtime as the only source of truth | Data loss on disconnect | Durable store + replay/snapshot |

Next: [08-serverless-functions](08-serverless-functions.md).
