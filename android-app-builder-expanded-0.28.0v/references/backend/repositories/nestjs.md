# Repository evidence — NestJS

## Snapshot

| Field | Value |
|---|---|
| Repository | `https://github.com/nestjs/nest.git` |
| Pinned commit | `bfebc75880b4b90f7e869a3bf3e691a6a1986783` |
| Latest release at audit | `v12.6.3` (2026-11-26); monorepo `package.json` version 12.0.0 (source baseline) |
| License | MIT (`LICENSE`, `package.json`) |
| Runtime | Node.js, TypeScript, ESM-first in v12, Express/Fastify/node:http adapters |
| Clone used | `/home/ubuntu/work/repos/nest` (shallow) |
| Runtime test | **Reference service built and tested**: 55/55 Vitest tests, production build, runtime against Keycloak |

## Inspected components

| Component | Path | What it showed |
|---|---|---|
| Modules/DI | `packages/core/injector/module.ts` lines 44–80 | Module class: imports/providers/controllers/exports |
| Versioning | `packages/common/enums/version-type.enum.ts`; `packages/core/nest-application.ts` lines 442–447 | URI/HEADER/MEDIA_TYPE/CUSTOM; `enableVersioning`; `VERSION_NEUTRAL` |
| Guards | `sample/19-auth-jwt/src/auth/auth.guard.ts` lines 13–51 | `CanActivate`, `Reflector` public metadata, Bearer extraction, `JwtService.verifyAsync` |
| Global guard registration | `sample/19-auth-jwt/src/auth/auth.module.ts` lines 10–28 | `APP_GUARD`, `JwtModule` |
| Microservices | `packages/microservices/enums/transport.enum.ts` | TCP/REDIS/NATS/MQTT/GRPC/RMQ/KAFKA |
| WebSockets | `packages/websockets`; `sample/02-gateways/src/events/events.gateway.ts` | `@WebSocketGateway`, `@SubscribeMessage`, `@MessageBody`, `@WebSocketServer`; Redis adapter sample |
| Outbox | `sample/37-outbox/` | Transactional outbox with `@nestjs/outbox`, Drizzle, Postgres/PGlite, relay, DLQ, TCP consumer |
| ESM | `@nestjs/core@12.6.3` package metadata | `"type": "module"`, `exports` `.js`, NodeNext imports |
| Tests | 365 `*.spec.ts` under `packages/` | Unit/spec coverage across core/common/platform/microservices/websockets |
| First-party packages | README table | `@nestjs/authentication`, `authorization`, `resilience`, `idempotency`, `outbox`, `webhooks`, `locks`, `storage`, `drizzle`, `typeorm` |
| GraphQL | README/package listing | Separate first-party package/repository, not in the core monorepo |

## Extracted patterns and actual use

| Pattern | Used in | How |
|---|---|---|
| Module boundaries | `01-service-architecture.md`; reference `src/app.module.ts` | Auth/Tenancy/Authz/RateLimit/Idempotency/Orders modules |
| Guard order | `01-service-architecture.md`; `src/app.module.ts` | JWT → tenant → policy → IP/subject limits |
| URI versioning | `11-api-versioning.md`; `src/app.ts` | `/v1/orders`, `/v1/openapi.json` |
| JWT guard pattern | `04-identity-oauth-oidc.md`; `src/auth/` | JWKS verifier, `@Public`, `@CurrentPrincipal` |
| WebSocket gateway | `07-realtime-events.md` | Channel auth, room joins, Redis adapter for replicas |
| Transactional outbox | `01-service-architecture.md`, `07-realtime-events.md`; `src/orders/outbox.ts` | Domain write + event row, relay, DLQ |
| ESM/NodeNext | `assets/backend/reference-service/` | `.js` relative imports, `tsconfig.build.json` |
| Testing | reference `test/` | Vitest + SWC decorator metadata, supertest, fake JWKS |

## Reference service facts

| Item | Value |
|---|---|
| Framework | NestJS 12.6.3, `@nestjs/platform-express` 12.6.3 |
| Module system | ESM (`"type": "module"`), TypeScript 5.9, `NodeNext` |
| Tests | 8 files, **55 tests**, ~3.3 s, 0 failures |
| Build | `tsc -p tsconfig.build.json` → `dist/`, clean |
| Runtime | Keycloak 26.8.2 realm, 12/12 conformance checks |
| Dependency audit | `npm audit --omit=dev` → 0 vulnerabilities |
| Deliberate simplifications | In-memory orders/outbox/idempotency/rate-limit stores; production replaces with Postgres/Redis/queue |

## Compatibility notes

- **ESM is the default in v12.** CommonJS examples/tutorials may not work unchanged. Use `.js`
  extensions in relative imports, `module: NodeNext`, and a build config that excludes tests.
- **Decorator metadata:** Vitest needs SWC (`unplugin-swc`) with `emitDecoratorMetadata`; plain
  esbuild/Vitest may not emit the metadata Nest DI requires.
- **GraphQL:** install `@nestjs/graphql` + `@apollo/server`/Mercurius separately; it is not in core.
- **Adapters:** Express is the default; Fastify is faster but middleware/plugin differences matter.
  The README cites NodeAdapter ~3% fewer req/s than Fastify, ~50% more than Express.
- **Versioning:** URI/header/media-type/custom are supported; pick one and document it. Header/media
  type need `Vary` for caches.
- **License:** MIT; retain the copyright/license notice. No copyleft obligation.

## What was not verified

No Kubernetes deployment, no Redis-backed rate limiter, no real queue/broker, no GraphQL gateway, no
mTLS/service mesh and no load test. The Dockerfile is reviewed but **not built** (no Docker daemon).
The outbox sample was read, not executed. Production claims for those areas are guidance, not
execution evidence.

## Receiving skill modules

`01-service-architecture.md`, `03-api-design.md`, `04-identity-oauth-oidc.md`,
`05-authorization-rbac-abac.md`, `06-multi-tenancy.md`, `07-realtime-events.md`,
`08-serverless-functions.md`, `10-rate-limits-resilience.md`, `11-api-versioning.md`,
`12-scalability-deployment.md`, `blueprints/modular-monolith.md`.
