# ADR-001: Select one background-job runtime for the NestJS monolith

- **Status:** Accepted for the reference blueprint; revisit only through a superseding ADR.
- **Date:** 2026-12-13.
- **Decision owner:** Backend architecture.

## Context

The existing runnable service is TypeScript/NestJS and its current outbox/worker are deliberately in-memory stand-ins. The next step needs durable asynchronous jobs without prematurely splitting the modular monolith. The user requested a comparison of BullMQ and Temporal and specifically asked not to install both by default. The job submission source must remain atomic with the PostgreSQL business transaction.

## Decision

Select **BullMQ only** as the default job library, with its documented PostgreSQL backend as the preferred deployment starting point because PostgreSQL is already the durable application store. The PostgreSQL outbox remains the system-of-record for dispatch intent. Use stable job IDs, outbox leases/fencing, unique tenant-scoped job keys, persisted job state, bounded retries, and idempotent handlers. BullMQ's separate backend API call is not magically included in the application's business transaction; the outbox closes that dual-write gap with at-least-once dispatch. Benchmark queue and business DB contention before production; if evidence favors Redis, use BullMQ with Redis instead (one backend at a time) and retain PostgreSQL outbox. Do not add both BullMQ backends as independent live queues.

Temporal is not selected. Its durable, replayable workflow-as-code and workflow history can justify an additional control plane for long-lived orchestrations, human waits, compensation/saga logic, or multi-day workflows. The named candidate is specifically `temporalio/sdk-java`, not a TypeScript SDK; adding it would introduce Java workers/runtime, cross-language contracts, and a Temporal service/operational boundary. That is disproportionate for ordinary short background jobs in this NestJS reference. A future Temporal decision requires measured long-running workflow requirements, a migration/ownership plan, SLO and operational capacity, and a new ADR. Never install both merely as a hedge.

## Consequences

- Keep HTTP API, repositories, domain services, relay and workers in the modular monolith/repository. Scale worker processes independently without splitting domain ownership.
- Persist business state, job control and outbox event in one transaction; use the queue only for delivery/execution scheduling.
- Model retries as at-least-once; every worker operation must be idempotent. Stable job ID only deduplicates while queue metadata is retained; the DB unique constraint/inbox is authoritative.
- Persist cancellation request and make job steps cooperatively cancellable. Cancellation does not undo already committed external effects.
- PostgreSQL queue storage may contend with application traffic; reserve separate connection budgets, observe waits/locks/vacuum, and benchmark production-like data. Redis is a future BullMQ backend option, not another queue engine.
- This ADR selects a reference architecture only. The archive adds no BullMQ, Redis, Temporal, or `pg` dependency and proves no live engine behavior.

## Evidence and scope

The cited BullMQ release snapshot declares `bullmq` 6.7.14 and MIT in `package.json`; its official current docs list a TypeScript SDK and PostgreSQL/Redis backends, and state at-least-once processing and handler idempotency. The Temporal Java SDK snapshot README describes Java workflow/activity authoring, Temporal workflow-as-code, and Apache-2.0 licensing. Current docs and snapshot limitations are captured in [SOURCE-EVIDENCE.md](SOURCE-EVIDENCE.md). These upstream statements are not independent reliability certification.
