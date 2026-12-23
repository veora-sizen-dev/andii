

## Distinct executable adapter workflows (additive)

The new `adapters/registry.json` and `scripts/backend/backend_workflow.py` turn the four repository assessments into independent workflows. Run `python3 scripts/backend/backend_workflow.py detect --root <project>` before generation to identify existing Appwrite, Supabase, NestJS, or Keycloak markers. Run `select --requirements requirements.json` to rank adapters, then generate into an empty target with `generate --adapter <name> --name <project> --requirements requirements.json --target <dir>`. The generator produces an adapter-specific manifest, environment template, deployment contract, migration or realm checklist, Android integration boundary, and integration-test contract. Validate with `validate --bundle <dir>`.

The generator is standard-library-only, refuses occupied targets by default, emits placeholders rather than secrets, and records the reviewed upstream commit and license. It preserves adapter distinctions: Appwrite remains a unified BaaS, Supabase remains Postgres/RLS-first, NestJS remains a custom modular service, and Keycloak remains an identity provider. A NestJS + Keycloak composition requires an explicit project decision; two BaaS systems or two identity owners are not silently combined. These generated files are executable workflow inputs and reviewable contracts, not deployment claims.
