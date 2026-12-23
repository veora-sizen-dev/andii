# Backend blueprints

Each blueprint is a starting architecture with a clear owner for identity, data, events and
deployment. They are intentionally opinionated; adapt them, but keep the one-owner rule.

| Blueprint | System of record | Identity | Best fit | Reference implementation |
|---|---|---|---|---|
| [BaaS-first](baas-first.md) | Supabase Postgres or Appwrite Databases | Supabase Auth or Appwrite Auth | Fast mobile CRUD, small team, low ops | Supabase Kotlin sample / Appwrite SDK (inspected, not run) |
| [Modular monolith](modular-monolith.md) | PostgreSQL | Keycloak (or a managed IdP) | Custom domain, complex authz, long-lived SaaS | NestJS reference service + RLS schema |
| [Identity federation](identity-federation.md) | Your database/BaaS | Keycloak | Enterprise SSO, MFA, SAML, B2B organizations | Keycloak realm + NestJS verifier |
| [Event-driven](event-driven.md) | PostgreSQL + outbox | Keycloak/NestJS | Multiple consumers, async workflows, integrations | Outbox in reference service + queue blueprint |
| [Composition matrix](composition-matrix.md) | — | — | Choosing/rejecting combinations | Decision table + anti-patterns |

## How to choose

1. If the product is mostly CRUD + auth + files + realtime and the team is small, start with
   [BaaS-first](baas-first.md).
2. If domain rules/authorization are the product, start with [Modular monolith](modular-monolith.md).
3. If enterprise SSO/MFA/federation is required, add [Identity federation](identity-federation.md) to
   either; Keycloak owns identity, your service owns authorization/data.
4. If reactions outnumber requests and multiple consumers need events, add
   [Event-driven](event-driven.md) to the monolith.
5. Never combine two systems that own the same decision. Check
   [Composition matrix](composition-matrix.md) before adding a second platform.

## Common invariants

Every blueprint keeps these invariants:

- The verified token is the authority for identity and tenant.
- Every data access is tenant-scoped in code and constrained in the database where possible.
- Every unsafe write has an idempotency/concurrency contract.
- Every event is versioned, tenant-scoped and idempotent to consume.
- Every service is stateless; state lives in a database, cache, queue or object store.
- Every deployment has health checks, graceful shutdown, migrations and a rollback plan.
