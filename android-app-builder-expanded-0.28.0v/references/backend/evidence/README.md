# Backend evidence index

All files here were produced during cycle 003 on 2026-12-12 (Europe/Berlin). They are copies of
runtime output, not hand-written claims. Paths are relative to the skill root.

| File | Produced by | Result |
|---|---|---|
| `nest-vitest.txt` | `npm test -- --run` in `assets/backend/reference-service` | 55/55 tests, 8 files |
| `npm-audit.json` | `npm audit --omit=dev --json` | 0 vulnerabilities |
| `rls-tests.txt` | `./run_rls_tests.sh` in `assets/backend/reference-sql` | 11/11 pytest tests |
| `keycloak-runtime-evidence.json` | `python3 runtime_checks.py` in `assets/backend/keycloak` | 12/12 checks |
| `openapi-lint.json` | `openapi_lint.py` against the live service | 0 findings |
| `policy-lint.json` | `policy_lint.py` against the reference source | 0 errors, 1 reviewed warning |
| `jwt-conformance.json` | `jwt_conformance.py` with a Keycloak service token and JWKS | 7/7 checks |
| `live-service-checks.json` | Keycloak user tokens against the live Nest service | 6/6 expected statuses |
| `live-rate-limit-check.json` | 90 concurrent reads against a 60-token bucket | 60×200, 30×429 |
| `live-idempotency-check.json` | Two identical POSTs and one changed-body POST | replay same ID; 409 on mismatch |
| `repository-evidence-verification.json` | `verify_repository_evidence.py` on pinned clones | 4/4 repositories verified |
| `backend-tool-tests.txt` | `python3 -m pytest tests/backend -q` | 12/12 tests |

## Environment

- Keycloak 26.8.2 distribution, dev mode, `http://localhost:8081`, realm `saas-reference`.
- PostgreSQL 16.16 on `127.0.0.1:5432`, database `saas_rls`, unprivileged role `saas_app`.
- NestJS reference service on `http://127.0.0.1:3100`, ESM build, Node.js 22.
- Python 3.12 with `pytest`, `PyJWT`, `cryptography`, `psycopg`.

The Keycloak test credentials (`admin/admin`, `saas-api-secret`, `Password123!`) exist only in the
local disposable environment and the setup script's documented defaults. They are not production
credentials. `setup_realm.py` is idempotent and should be run with secrets supplied by the
environment in any shared deployment.

## What is deliberately not here

Appwrite and Supabase full-stack runtime evidence is absent because no Docker daemon was available.
Their patterns are source-level evidence with pinned paths and lines, recorded in
`repositories/evidence.json` and the four repository reports. No screenshot or homepage claim is
used as a substitute for source inspection.
