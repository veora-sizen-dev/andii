# 13 · Security testing: break it before someone else does

## Threat model first

Write a short model before choosing tools:

| Asset | Adversary | Entry point | Impact if lost |
|---|---|---|---|
| Access/refresh tokens | Network attacker, malicious app | Android storage, logs, redirect | Account takeover |
| Tenant data | Other tenant, compromised account | API, realtime, storage URLs | Data breach |
| Admin actions | Insider, stolen admin token | Admin API, console | Privilege escalation |
| Signing keys/client secrets | Supply chain, repo leak | CI, env, image | Token forgery |
| File uploads | Anyone | Presigned URLs, functions | Malware, XSS, storage abuse |
| Webhooks | External sender | Public endpoint | Spoofed events, SSRF |

Then test the trust boundaries: client → API, API → DB, API → IdP, API → storage, service → service,
admin → tenant. A control that is not tested is a hope.

## OWASP API Security Top 10 (2023) checklist

| Risk | Test | Mitigation |
|---|---|---|
| API1 Broken object level authorization | Change IDs across tenants/users; expect 404/403 | Object-level policy, tenant-scoped queries, RLS |
| API2 Broken authentication | Wrong issuer/audience/signature/expiry; token replay | Strict JWT validation, short tokens, rotation |
| API3 Broken object property level authorization | Mass assignment: send `role`, `tenantId`, `ownerId` | DTO allow-list, never bind entities directly |
| API4 Unrestricted resource consumption | Large payloads, deep pagination, expensive queries, upload floods | Limits, timeouts, quotas, pagination caps |
| API5 Broken function level authorization | Call admin endpoints as member; change HTTP method | Default-deny policy, role checks per route |
| API6 Unrestricted access to sensitive business flows | Automate signup/reset/invite/purchase | Rate limits, CAPTCHA/step-up, anomaly detection |
| API7 Server-side request forgery | Webhook URL to `169.254.169.254`/internal host | Allow-list, DNS/IP checks, egress proxy |
| API8 Security misconfiguration | CORS `*`, debug endpoints, default secrets, verbose errors | Hardened config, headers, secret scanning |
| API9 Improper inventory management | Old versions/endpoints still live | Version inventory, deprecation, gateway routes |
| API10 Unsafe consumption of third-party APIs | Trusting provider data/redirects | Validate, timeout, circuit breaker, TLS |

## Authentication tests (must be automated)

| Test | Expected |
|---|---|
| No `Authorization` header | 401 problem+json |
| Malformed `Bearer`/empty token | 401 |
| Token signed by a different key | 401 |
| `alg: none` / HS256 confusion | 401 |
| Wrong issuer (including trailing slash) | 401 |
| Wrong audience | 401 |
| Expired token / `nbf` in future | 401 |
| ID token used as access token | 401 |
| Missing `tenant_id` claim | 401 |
| `tenant_id` wrong type (array/object) | 401 |
| Valid token, header tenant mismatch | 403 |
| Valid token, wrong role | 403 |
| Valid token, other tenant's resource ID | 404 (or 403 if existence is not sensitive) |

The reference `jwt-verifier.spec.ts` covers signature/issuer/audience/expiry/missing tenant;
`tenancy.e2e.spec.ts` covers header mismatch/missing header/format; `authz.e2e.spec.ts` covers role
and owner checks. Run them on every PR.

## Tenant isolation tests

Use three identities and two tenants:

```text
memberA (tenant-a), memberB (tenant-b), adminA (tenant-a)
resourceA (owner memberA), resourceB (owner memberB)
```

Assert read/update/delete/insert for every pair. Include list endpoints, search, export, realtime
channels and file URLs. A list endpoint that filters in the repository but not in the count query
leaks totals; test the count too.

## Injection and input validation

- SQL/NoSQL: parameterized queries/ORM bindings; test `' OR 1=1`, JSON operators, `$where`.
- Command injection: never pass user input to a shell; if unavoidable, allow-list and escape.
- Path traversal: `../../etc/passwd`, encoded variants, Unicode normalization.
- Template injection: user content in emails/PDFs/HTML templates.
- Deserialization: reject polymorphic JSON, limit depth/size, use DTOs.
- SSRF: webhook URLs, image fetch, PDF renderer; block link-local/private ranges and redirects.
- XXE: disable external entities in XML parsers.
- Mass assignment: send fields the client should not control; assert they are ignored/rejected.
- Header injection: CRLF in filenames/redirects; encode.

## Authorization tests

Build a matrix (subject × resource × action) and assert every cell. Include:

- Horizontal: same role, different owner.
- Vertical: member vs admin vs platform admin.
- Cross-tenant: header/path/body/ID manipulation.
- Missing decorator: a route without policy must 403.
- State-dependent: cannot delete a paid order, cannot approve own request.
- Bulk: a batch containing one forbidden item must not partially apply (or must report per-item).

## Rate limit and resource tests

- Burst until 429; assert headers and `Retry-After`.
- New window recovers.
- Per-tenant isolation: tenant A exhausting its budget does not block tenant B.
- Large body/deep JSON/zip bomb rejected before parsing.
- Pagination cap enforced; negative/overflow `limit`/`offset` rejected.
- Upload size/type/quota enforced; presigned URL cannot be reused for another key.
- Expensive search/report endpoints have stricter limits.

## Secrets and dependencies

- Secret scanning (gitleaks/trufflehog) in CI and pre-commit.
- Dependency audit (`npm audit`, `pip-audit`, OWASP Dependency-Check) on every build; fail on
  critical/high with a documented exception process.
- Container/image scanning (Trivy/Grype) and SBOM generation.
- Pin GitHub Actions by SHA; least-privilege tokens.
- Never log tokens, cookies, passwords, Authorization headers or PII. Add a log redaction test.
- Rotate secrets on a schedule and after any suspected exposure.

## Dynamic and manual testing

- Run OWASP ZAP baseline against a staging deployment with test accounts.
- Fuzz JSON bodies/query params with schemathesis or a property-based test.
- Test CORS with an evil origin; ensure no `Access-Control-Allow-Origin: *` with credentials.
- Test TLS (sslyze/testssl.sh), HSTS, secure headers, certificate chain.
- Test error responses for stack traces, SQL, internal hosts.
- Review admin endpoints separately; they are the highest-impact surface.
- Do a tabletop exercise for token/key compromise and tenant data deletion.

## CI gate (suggested order)

```bash
npm ci
npm run lint
npm run build
npm test                 # unit + e2e
npm audit --omit=dev --audit-level=high
python3 scripts/backend/policy_lint.py --root src
python3 scripts/backend/openapi_lint.py --spec http://localhost:3100/v1/openapi.json
python3 scripts/backend/jwt_conformance.py --help
python3 scripts/backend/validate_backend_pack.py --skill . --strict
```

Add DAST/ZAP and container scanning in the deployment pipeline. A green unit suite is not a security
assessment; it is the floor.

## Reporting

For every finding: severity (CVSS or team rubric), affected versions/endpoints, reproduction, impact,
fix, test that prevents regression, and disclosure/notification decision. Track to closure; do not
close a finding because the endpoint was removed without checking old versions.

## Executed evidence in this pack (cycle 003)

The reference stack was exercised against Keycloak 26.8.2 and PostgreSQL 16.16, not only type-checked:

| Check | Result | Evidence |
|---|---|---|
| NestJS unit/e2e (8 files) | 55/55 pass | `assets/backend/reference-service/evidence/vitest.txt` |
| PostgreSQL RLS as unprivileged role | 11/11 pass | `assets/backend/reference-sql/evidence/rls-tests.txt` |
| Keycloak discovery/token/introspection/PKCE/realm isolation | 12/12 pass | `assets/backend/keycloak/runtime-evidence.json` |
| JWT resource-server conformance | 7/7 pass (RS256, issuer, audience, tenant, exp) | `assets/backend/evidence/jwt-conformance.json` |
| OpenAPI lint on live `/v1/openapi.json` | 0 errors, 0 warnings | `assets/backend/evidence/openapi-lint.json` |
| Policy lint | 0 errors; one reviewed warning (`@Public` health controller) | `assets/backend/evidence/policy-lint.json` |
| Live tenant/auth matrix | 6/6: user A 200, wrong tenant 403, user B 200, no token 401, member delete 403, admin outbox 200 | `assets/backend/evidence/live-service-checks.json` |
| Live rate limit | 60 allowed, 30 rejected with `Retry-After` | `assets/backend/evidence/live-rate-limit-check.json` |
| Live idempotency | replay same ID; changed body 409 `idempotency_conflict` | `assets/backend/evidence/live-idempotency-check.json` |
| Python tooling | 12/12 tests, including negative JWT/policy/OpenAPI fixtures | `assets/backend/evidence/backend-tool-tests.txt` |

The health-controller warning is intentional: `/health/live` and `/health/ready` must be reachable
without a token for orchestrators. The policy linter reports it rather than silently exempting it,
so a reviewer can confirm the exception. The OpenAPI linter has an explicit probe allow-list and
still requires every business route to be versioned.

Next: [14-observability](14-observability.md).
