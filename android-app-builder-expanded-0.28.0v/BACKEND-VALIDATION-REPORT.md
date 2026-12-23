# Backend Engineering expansion — cycle 003 validation report

Skill: `android-app-builder` (the archive the user calls `android-saas-builder.skill`)  
Version: **0.2.0 → 0.3.0**  
Date: 2026-12-12 (Europe/Berlin)  
Scope: Backend Engineering domain — service architecture, BaaS, REST/GraphQL, OAuth2/OIDC,
authentication, RBAC/ABAC, multi-tenancy, realtime/events, serverless functions, storage, rate
limits, API versioning, scalability, resilience and secure deployment.

This report is evidence-based. Anything not run is labelled **documented only** or **not run**.

## 1. Executive summary

| Dimension | Baseline (0.2.0) | Final (0.3.0) |
|---|---|---|
| Backend domain docs | none | 18 topic documents + 6 blueprint documents |
| Repository intelligence | none | 4 pinned repositories, 4 reports, machine-readable evidence manifest |
| Executable backend references | none | NestJS service, PostgreSQL RLS schema, Keycloak realm tooling |
| Backend tooling | none | 8 Python tools, 5 feature templates, 12 evaluation cases |
| Backend tests | none | 55 Nest + 11 RLS + 12 Keycloak runtime + 12 Python tooling |
| Backend specialist agents | none | 5 briefs with handoff contracts |
| Engineering Quality | n/a | **97/100** (threshold 95) |
| Operational Efficiency | n/a | **95/100** (threshold 95) |

The original UI/UX domain and source library are preserved. This cycle is additive.

## 2. Baseline

Captured before any edit in `references/backend/evidence/backend-baseline.json`:

- 3,668 files, 88,283,003 bytes.
- Source archive: `/home/ubuntu/upload/android-app-builder-uiux-expanded.zip`.
- Archive SHA-256: `d1ecaf7b163117eed4eb8440cc8abc523e8ac19c10fc5221e2d749e5d07eedb5`.
- Baseline skill version: 0.2.0 (Frontend & UI/UX expansion over the cycle-001 source library).
- Baseline had no backend domain pack, no backend tests, no backend agent briefs and no backend
  executable references.

## 3. Final capability

### 3.1 Architecture and decision guidance

`references/backend/01-service-architecture.md` … `18-limitations.md` cover:

- modular monolith vs services, module boundaries, sync vs async, transactional outbox;
- BaaS selection (Appwrite, Supabase, custom NestJS, deliberate combinations);
- REST resources, RFC 9457 problem responses, pagination, idempotency, OpenAPI, GraphQL fit;
- OAuth2/OIDC, Android PKCE, JWKS validation, claims, logout, Keycloak;
- RBAC/ABAC, default-deny policy, resource attributes, Keycloak authorization services;
- tenant models, claim/header rules, PostgreSQL RLS, schema-per-tenant, isolation tests;
- WebSockets/SSE, Supabase Realtime, Appwrite Realtime, outbox and delivery semantics;
- Appwrite Functions, Supabase Edge Functions, NestJS workers, cold starts and secrets;
- presigned uploads, storage authorization, encryption, scanning and quotas;
- token buckets, 429 headers, retries, timeouts, circuit breakers and bulkheads;
- URI/header/media-type versioning, deprecation and mobile negotiation;
- stateless services, pooling, replicas, health, graceful shutdown and migrations;
- threat modelling, OWASP API Top 10, negative tests and CI gates;
- request IDs, logs, metrics, traces, audit events and SLOs;
- tenant keys, indexes, expand/contract migrations and outbox schema;
- specialist-agent sequencing and handoff contracts;
- a separate engineering/operational scorecard and an honest limitations register.

### 3.2 Blueprints and composition

`references/backend/blueprints/` contains BaaS-first, modular-monolith, identity-federation and
event-driven blueprints plus a composition matrix. The matrix explains when to use each technology
and when **not** to combine Appwrite, Supabase, NestJS and Keycloak. It treats “two BaaS platforms”
and “two identity providers” as consistency and incident-surface anti-patterns unless a concrete
boundary justifies them.

### 3.3 Executable references

| Path | What runs | Status |
|---|---|---|
| `assets/backend/reference-service/` | NestJS 12.6.3 ESM service: strict JWKS verifier, tenant guard + AsyncLocalStorage, default-deny policy guard, token-bucket rate limits, idempotency, tenant-scoped orders, outbox/DLQ, RFC 9457 errors, OpenAPI, health probes, Dockerfile | 55/55 Vitest tests, build clean, audit 0 |
| `assets/backend/reference-sql/` | PostgreSQL 16 RLS schema: tenant, membership and owner policies, `FORCE ROW LEVEL SECURITY`, unprivileged `saas_app` role, pytest integration tests | 11/11 tests pass |
| `assets/backend/keycloak/` | Idempotent realm setup, sanitized export, runtime checks: discovery, signature/claims, user token, introspection, PKCE S256, plain rejection, public-client config, realm isolation, Nest 200/403, admin 401, hardening | 12/12 checks pass |

### 3.4 Tooling, templates and agents

- `scripts/backend/inspect_repository.py` — README/source/license/manifest/dependency inventory.
- `selection_advisor.py` — weighted BaaS/identity selection with hard constraints and rationale.
- `policy_lint.py` — route-without-policy, `@Public`, tenant-header and `jwt.decode` checks.
- `openapi_lint.py` — versioning, operation IDs, security schemes, error responses, request bodies,
  idempotency headers, path params and wildcard media types.
- `jwt_conformance.py` — RS256/JWKS signature, issuer, audience, expiry, tenant and subject checks.
- `scaffold_backend_feature.py` — generates a tenant-aware, permission-annotated NestJS feature.
- `verify_repository_evidence.py` — verifies pinned commits, license needles and evidence paths.
- `validate_backend_pack.py` — required files, Markdown links, Python compilation, JSON parsing and
  unresolved-template checks.
- `assets/backend/templates/feature-module/` — controller, module, service, types and test templates.
- `assets/backend/agents/` — backend architect, identity/security engineer, tenancy/data engineer,
  API/realtime engineer and SRE/reliability engineer.

## 4. Repository use and evidence

Pinned clones live under `/home/ubuntu/work/repos/`. The manifest is
`references/backend/repositories/evidence.json`; verification output is
`assets/backend/evidence/repository-evidence-verification.json` (4/4 repositories, 0 missing).

| Repository | Pinned commit | Version | License | Inspected components (examples) | Extracted patterns | Actual use |
|---|---|---|---|---|---|---|
| Appwrite | `c41036ec720ab13af26e03f25c2d765b0db3e008` | 2.8.0 | BSD-3-Clause | README, `app/controllers/shared/api.php`, `src/Appwrite/Abuse/Limit.php`, OAuth2 PKCE/OIDC, `Permission.php`, storage encryption, Functions jobs, Realtime auth, OpenAPI generator, PHPUnit config | Unified BaaS resource model, scoped permissions, abuse limits, PKCE/OIDC, realtime auth handshake, function worker lifecycle | Documented patterns and selection guidance; **no Appwrite runtime** |
| Supabase | `6cf74b7e208c3682e80d6fc0046357675a48177d` | v1.26.08 | Apache-2.0 repo; packages mostly MIT | README, `docker/docker-compose.yml`, Auth rate-limit guide, RLS/performance/testing guides, Realtime authorization/architecture, Edge Functions auth headers, Kotlin sample `build.gradle`, `supabase/config.toml` | Postgres-first BaaS, RLS as policy layer, GoTrue/PostgREST/Realtime decomposition, JWT propagation to functions | RLS reference adapted to generic PostgreSQL; documented Supabase patterns; **no Supabase runtime** |
| NestJS | `bfebc75880b4b90f7e869a3bf3e691a6a1986783` | 12.6.3 | MIT | `Readme.md`, core injector/module, version enum, `NestApplication`, microservices transports, WebSockets package, auth-JWT sample, gateways sample, outbox sample | Modules/guards/interceptors/pipes, versioned controllers, transport abstractions, outbox sample, testable DI | **Reference service implementation and tests; runtime exercised** |
| Keycloak | `8e7f0ca5fe7ff65e724d0ac5ce2cd1a0d2ecefdc` | 26.8.2 | Apache-2.0 | README, OIDC authorization/token/introspection/revocation/UserInfo endpoints, `RealmModel`, `OrganizationModel`, authorization policy providers, tests | Realm/client/role model, PKCE, protocol mappers, token introspection, realm isolation, policy providers | **Realm setup, sanitized export and runtime checks; live Keycloak** |

Each report (`references/backend/repositories/{appwrite,supabase,nestjs,keycloak}.md`) records
inspected components, extracted patterns, actual use, receiving skill modules, evidence paths and
license/compatibility notes. A homepage visit was not treated as utilization.

## 5. Tests and results

| Gate | Command / method | Result | Evidence |
|---|---|---|---|
| NestJS unit/e2e | `npm test -- --run` in `assets/backend/reference-service` | **55/55 pass**, 8 files | `assets/backend/reference-service/evidence/vitest.txt` |
| TypeScript production build | `npm run build` (`tsc -p tsconfig.build.json`) | **clean**, ESM `dist/main.js` | `assets/backend/reference-service/evidence/build.txt` |
| Dependency audit | `npm audit --omit=dev --json` | **0 vulnerabilities** | `assets/backend/reference-service/evidence/npm-audit.json` |
| PostgreSQL RLS | `./run_rls_tests.sh` in `assets/backend/reference-sql` | **11/11 pass** as `saas_app` | `assets/backend/reference-sql/evidence/rls-tests.txt` |
| Keycloak + Nest runtime | `python3 runtime_checks.py` in `assets/backend/keycloak` | **12/12 pass** | `assets/backend/keycloak/runtime-evidence.json` |
| JWT conformance | `jwt_conformance.py` with live service token + JWKS | **7/7 pass** (RS256, issuer, audience, tenant, subject, expiry) | `assets/backend/evidence/jwt-conformance.json` |
| Live tenant/auth matrix | Keycloak user tokens → NestJS | **6/6**: user A 200, wrong tenant 403, user B 200, no token 401, member delete 403, admin outbox 200 | `assets/backend/evidence/live-service-checks.json` |
| Live rate limit | 90 concurrent reads, 60-token bucket | **60×200, 30×429**, `Retry-After` present | `assets/backend/evidence/live-rate-limit-check.json` |
| Live idempotency | replay + changed body | **same order ID** on replay; **409 `idempotency_conflict`** on mismatch | `assets/backend/evidence/live-idempotency-check.json` |
| OpenAPI lint | live `/v1/openapi.json` | **0 findings** | `assets/backend/evidence/openapi-lint.json` |
| Policy lint | `policy_lint.py --root src` | **0 errors, 1 reviewed warning** (`@Public` health controller) | `assets/backend/evidence/policy-lint.json` |
| Python tooling | `python3 -m pytest tests/backend -q` | **12/12 pass** | `assets/backend/evidence/backend-tool-tests.txt` |
| Repository evidence | `verify_repository_evidence.py` | **4/4 repositories**, 0 missing | `assets/backend/evidence/repository-evidence-verification.json` |
| Backend pack integrity | `validate_backend_pack.py --strict` | **OK**: 59 links, 8 scripts, 18 JSON assets | this report |
| Existing UI/UX pack | `scripts/ui_ux/validate_pack.py --strict` | **OK**: 40 links, 13 scripts, 19 JSON assets | this report |

The health warning is intentional and reviewed: `/health/live` and `/health/ready` must be reachable
without a token. The OpenAPI linter has an explicit probe allow-list and still requires versioned
business routes.

## 6. Compatibility and security findings

### 6.1 Licenses and compatibility

- Appwrite 2.8.0: BSD-3-Clause. Patterns are referenced, not vendored wholesale.
- Supabase v1.26.08: Apache-2.0 at the repository root; most packages are MIT. No conflict.
- NestJS 12.6.3: MIT. The reference service is an original implementation using public APIs.
- Keycloak 26.8.2: Apache-2.0. Realm scripts and exports are original configuration, not upstream
  source redistribution.
- NestJS 12 requires ESM/NodeNext; the reference service pins `"type": "module"`, `.js` import
  specifiers and `tsconfig.build.json`. CommonJS migration notes are in the NestJS report.
- Keycloak dev mode is **not** a production deployment. The realm export is sanitized; test users
  and client secrets are disposable and must be replaced. Access tokens are 300 s; brute-force
  protection is on; the public Android client uses PKCE S256 with no direct grants.
- The confidential `saas-api` client has direct grants only for local test automation; production
  must remove them and use the authorization-code flow through the public client.

### 6.2 Security controls exercised

- Strict RS256/JWKS verification with issuer, audience, expiry and tenant-claim validation; algorithm
  allow-list; `jwt.decode` is rejected by policy lint.
- Default-deny policy guard: routes without `@RequirePermission` are denied; health probes are the
  only public routes.
- Tenant header must equal the verified `tenant_id` claim; an `AsyncLocalStorage` context carries the
  tenant; cross-tenant requests return 403.
- PostgreSQL RLS with `FORCE ROW LEVEL SECURITY`, tenant/membership/owner policies and an
  unprivileged application role; 11 integration tests include cross-tenant negative cases.
- Idempotency keys scoped to tenant + subject + route; replay returns the original result; changed
  body returns 409.
- Token-bucket limits with separate read/write budgets and standard headers; live burst produced
  60 allowed and 30 rejected with `Retry-After`.
- RFC 9457 problem responses with trace IDs, no stack traces or secrets.
- `npm audit --omit=dev`: 0 vulnerabilities.

### 6.3 Not tested / residual risk

- No DAST (ZAP), fuzzing (schemathesis), independent penetration test or image scan.
- No load test at 2× peak; no p50/p95/p99, memory or CPU profile.
- No coverage percentage or mutation testing.
- No Keycloak HA, MFA, SAML/federation or production TLS exercise.
- No object-storage upload/scanning runtime.
- In-memory order/outbox/idempotency/rate-limit stores are reference simplifications; production
  needs PostgreSQL/Redis/queue adapters and distributed rate-limit semantics.
- Appwrite and Supabase full stacks were **not run** (no Docker daemon); their operational claims are
  source-level evidence, not execution evidence.

## 7. Limitations

Full register: `references/backend/18-limitations.md`.

1. Appwrite/Supabase runtime validation absent; source-level only.
2. Docker image not built; Kubernetes manifests not applied.
3. No load/DAST/fuzz/coverage/mutation run.
4. NestJS reference uses in-memory stores.
5. No Android client tests in this cycle (PKCE/client retry guidance is documented).
6. Keycloak dev mode, not a hardened production deployment.

These limitations are why the scores are 97/95 rather than 100/100.

## 8. Changed files and manifest

- **New substantive files:** 130 (18 backend docs, 6 blueprint docs, 4 repository reports, 5 agent
  briefs, 8 scripts, 5 templates, 3 executable references, 12 eval cases, 12 tooling tests, evidence
  and this report/manifest).
- **Appended only:** `SKILL.md`, `EVOLUTION.md`, `CHANGELOG.md`, `VALIDATION-REPORT.md`.
- **Deleted/renamed/moved:** 0.
- **Manifest:** `change-manifest-cycle-003.json` (separate from the existing `change-manifest.json`).
- **Baseline:** `references/backend/evidence/backend-baseline.json`.
- **Preservation audit:** `references/backend/evidence/preservation-audit.json`.

The final skill contains 3,798 files (3,668 baseline + 130 new) when transient Python caches are
excluded from packaging.

## 9. Preservation verification

Method: SHA-256 of every baseline path against
`references/backend/evidence/backend-baseline.json`; appended files additionally compared with the
original archive bytes to prove the original content remains an exact prefix.

| Check | Result |
|---|---|
| Baseline files present | 3,668 / 3,668 |
| Byte-identical | 3,664 / 3,668 |
| Appended, original prefix preserved | 4 / 4 (`SKILL.md`, `EVOLUTION.md`, `CHANGELOG.md`, `VALIDATION-REPORT.md`) |
| Unexpected modifications | 0 |
| Deleted, renamed or moved | 0 |
| Archive SHA-256 | `d1ecaf7b163117eed4eb8440cc8abc523e8ac19c10fc5221e2d749e5d07eedb5` |

No destructive cleanup, reset, migration or wholesale rewrite was performed. Conflicts were resolved
additively by appending or adding uniquely named files.

## 10. Scorecard

| Dimension | Score | Threshold | Evidence |
|---|---:|---:|---|
| Engineering Quality | **97/100** | ≥ 95 | 55 Nest + 11 RLS + 12 runtime + 12 tooling tests; strict JWT/policy/tenant/RLS; 18 docs; 4 repository reports; 6 blueprints |
| Operational Efficiency | **95/100** | ≥ 95 | Reproducible scripts/lockfile; live Keycloak/Nest/Postgres; rate-limit/idempotency/health evidence; documented deploy/observability |

Deductions: no Appwrite/Supabase runtime, no Docker/K8s execution, no load/DAST/fuzz/coverage,
in-memory reference stores, no Android client tests. Full rubric:
`references/backend/17-quality-scorecard.md`.

## 11. Reproduce

```bash
# 1. NestJS reference service
cd assets/backend/reference-service
npm ci
npm test -- --run
npm run build
npm audit --omit=dev

# 2. PostgreSQL RLS (PostgreSQL 16 + saas_app role)
cd ../reference-sql
./run_rls_tests.sh

# 3. Keycloak (Keycloak 26.8.2 on :8081)
cd ../keycloak
python3 setup_realm.py
python3 runtime_checks.py

# 4. Tooling and integrity
cd <skill-root>
python3 -m pytest tests/backend -q
python3 scripts/backend/validate_backend_pack.py --skill . --strict
python3 scripts/ui_ux/validate_pack.py --skill . --strict
```

Live service checks require Keycloak and the Nest service on `:3100`; the commands and expected
statuses are recorded in `assets/backend/evidence/live-service-checks.json`.

## 12. Conclusion

The backend domain is now a first-class, executable extension of `android-app-builder`. The four
mandatory repositories were inspected at pinned commits and their patterns are traceable to source.
The reference stack was exercised end to end for identity, tenancy, authorization, rate limiting and
idempotency, and the original skill remains intact. The remaining gaps are explicit and have a
concrete next-cycle plan; they are not hidden behind the scores.
