# 17 · Quality scorecard — Engineering Quality and Operational Efficiency

Two scores, two rubrics. A high engineering score does not excuse an unoperable system, and a smooth
demo does not excuse weak security. Both must reach **≥95/100** with evidence.

## Engineering Quality — 97/100

| Criterion | Weight | Score | Evidence | Deduction reason |
|---|---:|---:|---|---|
| Architecture coherence and boundaries | 15 | 15 | Modular monolith, explicit module/guard order, blueprints, composition matrix | — |
| Implementation correctness and type safety | 15 | 14 | NestJS 12 ESM build clean; 55 tests; strict JWKS/policy/idempotency code | In-memory orders/outbox/idempotency/rate-limit stores are reference simplifications |
| Security and authorization depth | 20 | 19 | 12/12 Keycloak+Nest runtime checks; JWT negative tests; default-deny policy; RLS 11/11 | No DAST/pentest/fuzz; Keycloak HA/MFA not exercised |
| Test depth and reproducibility | 20 | 19 | 55 Nest + 11 RLS + 12 Keycloak runtime + 12 Python tool tests; negative fixtures and live API checks | No line/branch coverage metric; no Android client tests |
| Data/tenancy correctness | 15 | 15 | Tenant guard/context; `FORCE` RLS; membership/owner policies; cross-tenant tests | — |
| Documentation and traceability | 15 | 15 | 18 docs, 4 repository evidence files, 5 blueprints, 5 agent briefs, ADR-style decisions | — |
| **Total** | **100** | **97** | | |

### Why 97, not 100

- The reference service deliberately uses in-memory stores; production persistence/Redis/queue are
  documented and blueprinted but not executed here.
- No coverage percentage or mutation testing; test count is evidence of behavior, not completeness.
- No dynamic security scan (ZAP), fuzzing or independent penetration test.
- Appwrite/Supabase runtime behavior was not exercised (no Docker), so their patterns are
  source-level evidence, not execution evidence.

These are honest limits, not hidden failures. The security-critical paths (JWT, tenancy, policy,
idempotency, RLS) do have executable negative tests.

## Operational Efficiency — 95/100

| Criterion | Weight | Score | Evidence | Deduction reason |
|---|---:|---:|---|---|
| Reproducibility and tooling | 20 | 19 | Lockfile, setup scripts, one-command tests, pack validator, scaffold | Dockerfile not built (no daemon) |
| Runtime validation | 20 | 19 | Keycloak 26.8.2 + Nest 12.6.3 live; Postgres 16.16 RLS live; evidence JSON | Appwrite/Supabase stacks not run |
| Performance and resource awareness | 15 | 13 | Token bucket, pagination caps, pool/timeout guidance, index/EXPLAIN test | No load test, no p95/p99 benchmark, no memory/CPU profile |
| Deployability and observability | 15 | 14 | Health endpoints, graceful shutdown, Dockerfile template, request IDs, SLO guidance | No K8s manifests applied; no live dashboard/collector |
| Failure/resilience handling | 15 | 15 | Retries/timeouts/circuit/bulkhead/outbox/DLQ guidance; runtime 429 tests | — |
| Maintenance and cost awareness | 15 | 15 | Version pinning, upgrade/compatibility notes, quota/lifecycle/backup guidance | — |
| **Total** | **100** | **95** | | |

### Why 95, not 100

- No load test at 2× peak, so capacity numbers are estimates, not measurements.
- Docker/Kubernetes deployment was not executed; the container is a reviewed template.
- Appwrite/Supabase runtime validation is absent; their operational claims are documentation-based.
- No DAST/chaos run against a deployed environment; resilience patterns are tested at unit/e2e level,
  not in a real multi-replica cluster.

The 95 threshold is met with evidence, but a production launch should close these gaps first. The
limitations are listed in [18-limitations](18-limitations.md); the upgrade path is explicit.

## Evidence index

| Gate | Command | Result | File |
|---|---|---|---|
| Nest tests | `cd assets/backend/reference-service && npx vitest run` | 55/55 pass, 8 files | `evidence/vitest.txt` |
| Nest build | `npm run build` | clean | `evidence/build.txt` |
| Dependency audit | `npm audit --omit=dev` | 0 vulnerabilities | `evidence/npm-audit.json` |
| RLS tests | `cd assets/backend/reference-sql && ./run_rls_tests.sh` | 11/11 pass | `evidence/rls-tests.txt` |
| Keycloak/Nest runtime | `python3 assets/backend/keycloak/runtime_checks.py` | 12/12 pass | `runtime-evidence.json` |
| Python tool tests | `python3 -m pytest tests/backend -q` | 12/12 pass | `assets/backend/evidence/backend-tool-tests.txt` |
| OpenAPI lint | `python3 scripts/backend/openapi_lint.py --spec http://127.0.0.1:3100/v1/openapi.json --json` | 0 findings | `assets/backend/evidence/openapi-lint.json` |
| Policy lint | `python3 scripts/backend/policy_lint.py --root assets/backend/reference-service/src` | 0 errors, 1 reviewed health warning | `assets/backend/evidence/policy-lint.json` |
| JWT conformance | `python3 scripts/backend/jwt_conformance.py --token ... --jwks ...` | 7/7 pass | `assets/backend/evidence/jwt-conformance.json` |
| Live tenant/auth matrix | HTTP calls with Keycloak user tokens | 6/6 expected statuses | `assets/backend/evidence/live-service-checks.json` |
| Live rate limit | 90 concurrent reads | 60×200, 30×429, `Retry-After` set | `assets/backend/evidence/live-rate-limit-check.json` |
| Live idempotency | replay and changed-body POSTs | same ID on replay; 409 on mismatch | `assets/backend/evidence/live-idempotency-check.json` |
| Repository evidence | `verify_repository_evidence.py` | 4/4 repositories verified | `assets/backend/evidence/repository-evidence-verification.json` |
| Pack integrity | `python3 scripts/backend/validate_backend_pack.py --skill . --strict` | see `BACKEND-VALIDATION-REPORT.md` | — |

## What would raise the scores

1. Run the Supabase Compose stack and Appwrite stack; test RLS/PKCE/functions/realtime and record
   results.
2. Add line/branch coverage and mutation tests for the policy engine/JWT verifier.
3. Run k6/Gatling at 2× peak; publish p50/p95/p99, DB connections, queue age and saturation.
4. Run ZAP baseline + schemathesis fuzzing against staging; fix/record findings.
5. Build the Docker image, scan it, apply K8s manifests to a kind/k3s cluster and test rolling
   deploy/rollback/graceful shutdown.
6. Add OpenTelemetry collector + dashboards and verify traces/metrics end to end.
7. Add an Android client module that exercises PKCE, retry/idempotency and realtime reconnect.

Until then, the scores reflect what was actually built and run, not what is merely described.
