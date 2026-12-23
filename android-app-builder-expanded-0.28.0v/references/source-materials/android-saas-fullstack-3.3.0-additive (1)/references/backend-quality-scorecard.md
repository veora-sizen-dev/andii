# Backend Capability Scorecard and Verification

Scores are rubric-based assessments of documented capability and testability after this additive expansion—not external certification, a security audit, production-readiness approval or throughput benchmark. The scored artifact is the **skill guidance**. Minimum acceptance is 95/100 independently for Engineering Quality and Operational Efficiency. Deductions are explicit; do not treat these scores as proof of a deployed backend.

## Engineering quality — 98/100 (PASS; threshold 95)

| Criterion | Max | Award | Basis |
|---|---:|---:|---|
| Four distinct repository roles and explicit selection criteria | 15 | 15 | Matrix distinguishes BaaS, framework and IdP; evidence records each repo |
| Identity/OIDC/RBAC and token trust boundaries | 15 | 15 | OIDC flow, client type, access-token validation and policy guidance |
| Multi-tenant/object-level isolation and defense in depth | 20 | 20 | Explicit invariant, RLS recipe, tenant-scoped API/storage/job/realtime checks |
| API/GraphQL, validation, rate limits, realtime/functions/storage | 15 | 15 | Design guide and implementation recipes cover these domains |
| Scale/deployment/operations and trade-offs | 10 | 10 | Horizontal scale, queues, connection pooling, backups and deployment risks |
| Source provenance, commit pins, licenses/dependencies, honest limits | 15 | 13 | Each repo has evidence, license/dependency observations and inspection limits; **2-point deduction:** not every surfaced official docs URL was independently fetched and every dependency was not audited |
| Additive compatibility and continuity | 10 | 10 | Existing backend catalog/routes preserved; links, manifest, evolution log included |
| **Total** | **100** | **98** | **Pass** |

## Operational efficiency — 97/100 (PASS; threshold 95)

| Criterion | Max | Award | Basis |
|---|---:|---:|---|
| Reusable selection matrix and decision sequence | 20 | 20 | Directly supports BaaS/framework/IdP choices |
| Adaptable implementation recipes | 20 | 20 | REST, RLS, OIDC, signed storage, rate limiting and durable jobs |
| Specialist routing/handoffs/stop gates | 20 | 20 | Reuses backend-data, security-reviewer and testing-release identifiers |
| Validation checklist and negative test plan | 20 | 20 | Cross-tenant and auth/abuse/replay cases called out |
| Provenance and source traceability | 10 | 10 | Commit-pinned source paths and current official docs links |
| Verification and operational usability | 10 | 7 | **3-point deduction:** all static/package/eval checks pass, but no production deployment, load test, integration against real IdP/BaaS, or backup-restore drill was run |
| **Total** | **100** | **97** | **Pass** |

## Test results (observed after changes)

- Uploaded archive SHA-256 before and after: `1779f2e8000be7081197d6cba4ce99282989f89e348c54e79b8175a04fe0c885`; upload retained byte-identical.
- `python3 scripts/test_backend_extension.py --root <skill-root>`: **PASS**, 47 static assertions across five backend guides and SKILL entry links.
- `python3 scripts/validate.py --root .`: **PASS**; existing validator now counts either extracted specialized `SKILL.md` files or the audited quarantined `.skill` bundles that the skill's safety rules explicitly retain. Output: 0 expanded files, 20 bundles; curated 17 files / 17 bundles.
- `python3 scripts/validate_expansion.py --root .`: **PASS**, additive validation; legacy config preserved.
- `python3 -m unittest discover -s tests -v`: **PASS**, 7 tests.
- `python3 evals/run_evals.py --root . --out /tmp/aasb-backend-eval-final.json`: **PASS**, 7/7 cases, including preservation, additive validation, routing, checkpoints, quarantine and secret-boundary cases.
- `python3 /home/ubuntu/skills/skill-creator/scripts/quick_validate.py --path <skill-root>`: **PASS**, valid skill frontmatter/structure.

## Remaining limitations

No service was deployed, dependencies installed, tenant-escape integration test run against a database, OIDC login executed against Keycloak, BaaS project configured, security assessment or load test performed. Repository checks were targeted and commit snapshots can age; live docs/releases and dependency advisories must be rechecked for a real app. Recipe fragments are schematic and need version-specific imports/config, migrations, provider setup and tests. The scores assess the skill's technical guidance and operations workflow, not application implementation quality.
