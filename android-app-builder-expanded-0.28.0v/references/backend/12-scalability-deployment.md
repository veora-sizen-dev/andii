# 12 · Scalability and secure deployment

## Scale the boring way first

Before adding shards, microservices or a service mesh, exhaust the cheap wins:

1. Fix the slow query and add the right index.
2. Remove N+1 calls; batch/join deliberately.
3. Cache immutable/hot reads with a tenant-aware key and a short TTL.
4. Move non-critical work to a queue/outbox.
5. Add a read replica for reporting/read-heavy endpoints.
6. Make the API stateless and run more replicas behind a load balancer.
7. Only then consider partitioning/sharding or service extraction.

Measure with production-like load: p50/p95/p99 latency, throughput, error rate, DB connections, CPU,
memory, queue depth. Averages hide the tail that users feel.

## Stateless API, externalized state

| State | Where it belongs | Not |
|---|---|---|
| Sessions | IdP/session store or signed token | Process memory |
| Uploads | Object storage | Local disk |
| Rate-limit counters | Redis/managed limiter | Process memory (unless single replica) |
| Idempotency records | Redis/Postgres with TTL | Process memory |
| Background jobs | Durable queue/DB outbox | In-process timer only |
| Cache | Redis/CDN with tenant keys | Unbounded local map |

A stateless process can be killed at any time. That is the property that enables rolling deploys,
autoscaling and crash recovery. Test it: kill a replica mid-request and verify the client retries
successfully (with idempotency).

## Database connections and pooling

Postgres connections are expensive. Each API replica with a pool of 20 and 20 replicas can exhaust
the database. Use:

- A small per-replica pool (e.g., 5–10) sized to `max_connections` minus admin/migration headroom.
- PgBouncer/Supavisor in transaction mode for serverless/high-replica workloads; understand
  prepared-statement/session-state limitations.
- Separate pools for read replicas/reporting; do not let analytics starve OLTP.
- Statement timeouts and `idle_in_transaction_session_timeout`.
- Queue-based workers with their own pool, not the API pool.

## Caching

Cache only when the cost of staleness is understood:

- Key includes tenant, resource, version/locale.
- TTL + explicit invalidation on write; never cache authorization decisions longer than the token.
- Cache-aside with a single-flight lock to avoid stampedes.
- Negative caching for 404s, short TTL, to prevent enumeration hammering.
- `Cache-Control`/`ETag` for HTTP caches; `Vary` on auth/tenant/version headers where relevant.
- Do not cache PII in a shared CDN without encryption/access control.

## Queues and backpressure

- Use a durable queue (SQS, RabbitMQ, Kafka, Redis Streams/BullMQ) for work that must survive a
  restart.
- Set visibility timeouts/heartbeats; a worker that dies mid-job must be retried.
- Dead-letter after N attempts; alert on DLQ depth.
- Per-tenant concurrency/fairness to prevent starvation.
- Idempotent consumers; dedupe by event ID.
- Monitor queue age, not just depth; an old message is a latency bug.

## Health checks

| Endpoint | Checks | Used by | Must not |
|---|---|---|---|
| `/health/live` | Process is running, event loop responsive | Kubernetes liveness | Check DB/external deps (would restart on dependency outage) |
| `/health/ready` | DB/cache/broker reachable, migrations applied, shutting down? | Load balancer/readiness | Be expensive; cache the result briefly |
| `/health/startup` | Initial warm-up complete | Kubernetes startup | Block forever |

Return `200` with a small JSON body; `503` when not ready. Do not expose dependency credentials or
internal hostnames. The reference service exposes live/ready controllers.

## Graceful shutdown

On `SIGTERM`:

1. Mark readiness false; stop accepting new requests.
2. Stop claiming new jobs; let in-flight requests finish within a deadline.
3. Flush logs/metrics/traces.
4. Close DB/queue connections.
5. Exit; if the deadline passes, exit non-zero and let the orchestrator kill.

NestJS `app.enableShutdownHooks()` and `OnModuleDestroy` help; the container/orchestrator needs a
`terminationGracePeriodSeconds` longer than the drain window.

## Zero-downtime migrations (expand/contract)

Never deploy a destructive schema change in one step. Use:

1. **Expand**: add nullable column/table/index (concurrently), dual-write, backfill in batches.
2. **Migrate**: deploy code that reads old+new, feature-flag the switch.
3. **Contract**: stop writing old, drop old column/table after a verification window.

Rules:

- Migrations are forward-only in production; keep a tested rollback/restore plan.
- `CREATE INDEX CONCURRENTLY` outside a transaction; monitor progress.
- Backfill in idempotent batches with throttling; do not lock the table.
- Never rename a column in place; add new, dual-write, migrate reads, drop old.
- Test migrations on a production-size snapshot, not an empty DB.
- Separate migration credentials from runtime credentials; runtime role has no DDL.

## Containers and Kubernetes

The reference service includes a multi-stage, non-root `Dockerfile` with a healthcheck. **It was not
built in this environment (no Docker daemon), so treat it as a reviewed template.** Production
hardening:

- Pin base images by digest; rebuild regularly for CVEs.
- Run as non-root, read-only root filesystem, drop capabilities, no privilege escalation.
- Set CPU/memory requests/limits; a memory limit without a JVM/Node heap setting causes OOM kills.
- Use secrets from a secret manager, not baked images/env files in Git.
- Network policies: default deny; allow only DNS, DB, cache, broker, object storage, IdP.
- PodDisruptionBudget, anti-affinity, topology spread for HA.
- Ingress with TLS, HSTS, request size/time limits, and a WAF/rate limiter at the edge.
- Do not expose the Keycloak admin port or the database publicly.

## Keycloak and BaaS deployment notes

- Keycloak: run `start` (not `start-dev`) with a supported JVM, external Postgres, Infinispan cache,
  `KC_HOSTNAME`, `KC_PROXY_HEADERS`, TLS termination at a trusted proxy, and a backed-up DB before
  upgrades. Test realm import/export and admin API access. HA requires a shared DB and a clustered
  cache; read the version's HA guide rather than guessing.
- Supabase: the Docker Compose stack is many services (Studio, GoTrue, PostgREST, Realtime, Storage,
  Edge Runtime, Postgres, Supavisor). Pin image versions, set JWT secrets/keys, pool sizes and resource
  limits. The compose file is a development/reference topology, not a production HA design.
- Appwrite: understand the worker/queue/executor topology, MariaDB/Postgres choice, Redis, S3 and
  Open Runtimes. Back up the database and storage consistently; test upgrades in staging.

## Backup, DR and retention

- Database: PITR/continuous archiving + daily snapshots; test restore quarterly.
- Object storage: versioning + cross-region replication if the RPO requires it.
- Keycloak: database backup plus realm export; test that a restored realm can issue tokens.
- Define RPO/RTO per data class; a single "backup" checkbox is not a plan.
- Encrypt backups; restrict access; audit restores.
- Retention: delete tenant data per contract; legal holds override; document exceptions.

## Capacity planning

Estimate:

- Peak RPS × average latency = concurrent requests (Little's Law).
- DB connections = replicas × pool size + workers + admin headroom.
- Queue workers = arrival rate × average processing time / target utilization.
- Storage = objects × average size × replication factor + versions.
- Token/JWKS cache and rate-limit memory.

Load-test at 2× expected peak; find the knee, then set autoscaling and alerts below it. A system that
works at 50% CPU may still fail at 80% because of connection pools or lock contention.

## Deployment checklist

- [ ] Build is reproducible; dependencies locked; image scanned.
- [ ] Migrations are expand/contract and tested on a snapshot.
- [ ] Readiness/liveness/startup probes configured.
- [ ] Graceful shutdown drain > longest request.
- [ ] Secrets from a manager; no secrets in env files/images.
- [ ] TLS/HSTS, secure headers, CORS exact origins.
- [ ] Rate limits at edge and app; WAF for common attacks.
- [ ] Backups/PITR tested; restore runbook exists.
- [ ] Dashboards/alerts for latency, errors, saturation, DB/queue.
- [ ] Rollback plan and feature flags for risky changes.
- [ ] Keycloak/BaaS upgrades tested in staging; version pinned.

Next: [13-security-testing](13-security-testing.md).
