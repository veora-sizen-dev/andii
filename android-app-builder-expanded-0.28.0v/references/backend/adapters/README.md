# Distinct backend adapter workflows

This additive adapter layer operationalizes the existing Appwrite, Supabase, NestJS, and Keycloak research without merging their runtimes or claiming feature parity. The machine-readable source of truth is `registry.json`; each adapter preserves its upstream URL, reviewed commit, release, license, runtime, Android boundary, migration model, deployment model, identity ownership, and source evidence.

## Workflow

First detect existing integrations with `python3 scripts/backend/backend_workflow.py detect --root <project>`. The command searches bounded project metadata for adapter markers and reports conflicts. Then select a backend with the existing `selection_advisor.py`, or run `backend_workflow.py select --requirements requirements.json`. Generate only into a new or empty target: `python3 scripts/backend/backend_workflow.py generate --adapter supabase --name threadline --requirements requirements.json --target generated/backend`. The generator refuses an occupied target unless `--force` is explicitly supplied, and it never writes outside the target.

The generated bundle contains `backend-manifest.json`, `.env.example`, `deployment/README.md`, `migrations/001_initial.sql`, `android-integration.md`, and `tests/integration-contract.md`. These are contracts and starting templates, not proof that a service is deployed. Secrets are represented by placeholders only. The Android document describes public endpoints, PKCE/OIDC or SDK boundaries, and explicitly excludes service/admin keys.

## Adapter boundaries

Appwrite generates document/collection, function, storage, and realtime guidance; it does not emit SQL RLS or NestJS modules. Supabase generates PostgreSQL migration/RLS, Auth/Realtime/Edge guidance, and the supabase-kt/HTTP Android boundary; it does not generate Keycloak realms. NestJS generates modular-service, dependency-injection, OpenAPI, health, and migration contracts; it requires an explicitly selected database, identity provider, and queue. Keycloak generates realm/client/PKCE/federation guidance and sanitized configuration placeholders; it is never presented as the API, database, storage, or rate-limit layer.

The policy is one system of record and one identity owner. A NestJS + Keycloak composition is explicit and supported; Appwrite + Supabase or two identity providers are refused by the generator unless the requirements file declares an interface-change proposal for human review.

## Verification

Run `python3 scripts/backend/backend_workflow.py validate --bundle <generated/backend>` to verify manifest schema, adapter-specific required files, secret safety, and no accidental cross-adapter markers. Run the existing `validate_backend_pack.py --skill <skill> --strict` after changing the skill. The workflow is standard-library-only and offline; live Appwrite/Supabase/Keycloak/NestJS deployment tests remain separate runtime evidence.
