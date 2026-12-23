# 18 · Limitations: what was actually run, and what was not

This pack distinguishes **executed evidence** from **source-level guidance**. The distinction is not
bureaucracy; it tells you which claims you can trust today and which need validation in your
environment.

## Executed in this cycle

| Area | What ran | Result |
|---|---|---|
| NestJS reference service | Build, 55 Vitest tests, live process on port 3100 | pass |
| Keycloak 26.8.2 | Dev-mode server, realm provisioning, discovery/token/introspection/PKCE/realm-isolation checks | 12/12 pass |
| PostgreSQL 16.16 | RLS schema + 11 pytest integration tests as unprivileged role | 11/11 pass |
| Nest + Keycloak integration | Service token/user token, tenant mismatch, RBAC, OpenAPI; 6/6 live auth matrix | pass |
| Dependency audit | `npm audit --omit=dev` | 0 vulnerabilities |
| JWT conformance | Live service token against Keycloak JWKS | 7/7 pass |
| OpenAPI lint | Live `/v1/openapi.json` | 0 findings |
| Policy lint | Reference source | 0 errors, 1 reviewed health warning |
| Rate limit / idempotency | 90-request burst; replay and conflict POSTs | 60×200/30×429; replay same ID; 409 on mismatch |
| Python tooling | Unit tests for the backend scripts | 12/12 pass |

## Not executed (documented only)

| Area | Why not | Risk | What to do |
|---|---|---|---|
| Appwrite server/console/functions/storage | No Docker daemon; Appwrite needs its full stack | Source-level claims may differ from a deployed version | Run the official compose stack, test auth/PKCE, permissions, functions, storage, limits |
| Supabase stack (GoTrue/PostgREST/Realtime/Storage/Edge) | No Docker daemon; many services | RLS behavior tested standalone, not through PostgREST/Realtime | Run Compose, test RLS through roles, Realtime private channels, Edge `verify_jwt` |
| Android client | No Android build in this backend cycle | Token storage/PKCE/deep-link integration untested | Build a small AppAuth/supabase-kt client; test refresh/retry/reconnect |
| Docker image | No Docker daemon | Dockerfile syntax/runtime not proven | Build, scan, run as non-root, test healthcheck/shutdown |
| Kubernetes manifests | No cluster | Probes/scaling/network policy not proven | Apply to kind/k3s; test rolling deploy/rollback/PDB |
| Load/performance test | Time/environment | Capacity/p95/p99 unknown | k6/Gatling at 2× peak; tune pools/limits |
| DAST/fuzzing/pentest | Time/environment | Unknown runtime vulnerabilities | ZAP baseline, schemathesis, independent review |
| Keycloak HA/cluster | Single dev instance, H2 | Failover/upgrade behavior unknown | External Postgres + Infinispan cluster + TLS/proxy |
| MFA/passkeys/SAML/social brokering | Not configured | Flows/claim mapping untested | Configure and test each flow, including account linking |
| Email/SMS/push | No provider credentials | Verification/notification flows untested | Use a sandbox provider; test rate limits/templates |
| Billing/payment | Out of scope | Not covered | Separate PCI/payment design |
| Coverage/mutation testing | Not configured | Test completeness unknown | Add c8/nyc + Stryker; set thresholds |
| Secrets manager/KMS | Not provisioned | Rotation/access policy untested | Integrate Vault/KMS/cloud secret manager |

## Compatibility caveats

- **Versions move.** The audit pins commits/releases as of 2026-12-12: Appwrite 2.8.0, Supabase
  v1.26.08, NestJS 12.6.3, Keycloak 26.8.2. Newer releases may change APIs, defaults or supported
  runtimes. Re-verify before adopting.
- **Line numbers drift.** Repository evidence cites paths/lines from the pinned commits; a later clone
  may shift them. Use the path/function name as the stable reference.
- **Supabase is a platform monorepo.** Core services are separate repositories/images; the root
  license does not automatically cover every package/image. Audit the specific component.
- **Appwrite/Supabase runtime behavior** was not exercised. Rate-limit semantics, realtime
  authorization, function cold starts and storage policies are source/doc-level claims.
- **Keycloak 26 user profile** hides unmanaged attributes by default. The reference realm enables them
  for disposable testing; production should define managed attributes with validation/permissions.
- **NestJS 12 ESM** breaks CommonJS tutorials; relative imports need `.js`, Vitest needs SWC metadata.
- **RLS** was tested on PostgreSQL 16.16, while Supabase Compose uses PostgreSQL 17.x. The SQL syntax is
  compatible, but test on your target major and with your actual roles/extensions.
- **Docker/K8s/Helm** artifacts are templates, not verified deployments. Treat image digests, resource
  limits, probes and network policies as review items.
- **No production IdP.** The reference realm uses test users/passwords and direct grants for
  convenience. Never ship those settings.

## Security limitations

- The reference service uses in-memory stores for orders, outbox, idempotency and rate limits. A
  restart loses data; multiple replicas do not share limits. Replace with PostgreSQL/Redis/queue.
- The Keycloak realm uses a dev-mode server, H2, HTTP, test secrets and a `fullScopeAllowed` API client
  so realm roles appear. Production needs TLS, external DB, secret rotation, managed attributes and a
  stricter scope/role mapping.
- The RLS schema is a reference; it does not cover every tenant-owned table, background job, cache or
  file path. Extend the pattern and tests to your full model.
- No independent security review, DAST or fuzzing. The negative tests cover known boundaries, not all
  attack surfaces.
- The Android app is out of scope for this cycle; token storage, deep-link hijacking, certificate
  pinning and root/jailbreak threats are not tested here.

## Operational limitations

- No load test, so no evidence for capacity, pool sizing, autoscaling thresholds or p99.
- No live dashboards/traces/collector; observability guidance is not wired to a backend.
- No backup/restore drill against a production-size database; the RPO/RTO guidance is a plan.
- No multi-region/DR test; no chaos run against a deployed cluster.
- No cost benchmark; BaaS/serverless costs depend on plan and traffic.

## Next-cycle candidates

1. Run Appwrite and Supabase Compose stacks; record auth/RLS/realtime/function/storage evidence.
2. Add a minimal Android client (AppAuth + Retrofit/OkHttp) and test PKCE, refresh, retry, realtime.
3. Add coverage/mutation testing and a security CI pipeline (ZAP, schemathesis, Trivy, gitleaks).
4. Build/scan the Docker image; deploy to kind/k3s; test rolling deploy, PDB, graceful shutdown.
5. Add OpenTelemetry collector, dashboards and a k6 load test with published SLOs.
6. Test Keycloak HA with external Postgres/Infinispan and MFA/passkeys/SAML brokering.
7. Add a production PostgreSQL migration/backfill/restore drill on a large synthetic dataset.
8. Add GraphQL (if a real use case exists) with depth/complexity limits and persisted queries.

These are improvements, not excuses. The current pack is usable as a design and reference
implementation; production adoption still requires environment-specific validation.
