#!/usr/bin/env python3
"""Generate distinct, migration-safe backend contract bundles.

This tool writes contracts and templates only; it does not install runtimes,
contact services, create secrets, or claim deployment success.

Commands:
  detect   find existing adapter markers in a bounded project tree
  select   rank adapters from a requirements JSON file
  generate create an adapter-specific contract bundle in an empty target
  validate validate a generated bundle and secret/cross-adapter safety
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "references/backend/adapters/registry.json"
ADAPTERS = ("appwrite", "supabase", "nestjs", "keycloak")
MARKERS = {
    "appwrite": ("appwrite", "APPWRITE_ENDPOINT", "APPWRITE_PROJECT_ID"),
    "supabase": ("supabase", "SUPABASE_URL", "SUPABASE_ANON_KEY", "supabase/config.toml"),
    "nestjs": ("@nestjs/", "nestjs", "NestFactory"),
    "keycloak": ("keycloak", "KEYCLOAK_ISSUER", "realm-export.json"),
}


def load_registry() -> dict:
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def bounded_files(root: Path):
    ignored = {".git", "node_modules", "build", "dist", ".gradle", "target"}
    for path in root.rglob("*"):
        if path.is_file() and not any(part in ignored for part in path.parts):
            try:
                if path.stat().st_size <= 1_000_000:
                    yield path
            except OSError:
                continue


def detect(root: Path) -> dict:
    hits = {adapter: [] for adapter in ADAPTERS}
    for path in bounded_files(root):
        rel = str(path.relative_to(root))
        haystack = rel.lower()
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        sample = (haystack + "\n" + text[:200_000]).lower()
        for adapter, markers in MARKERS.items():
            found = [marker for marker in markers if marker.lower() in sample]
            if found:
                hits[adapter].append({"path": rel, "markers": found})
    return {"root": str(root), "detected": {k: v for k, v in hits.items() if v}, "conflict": sum(bool(v) for v in hits.values()) > 1}


def requirements(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("requirements must be a JSON object")
    return data


def score(adapter: str, req: dict) -> tuple[int, list[str]]:
    score = 0
    reasons = []
    if adapter == "appwrite":
        score += 5 * int(req.get("time_to_market", 3)) + 3 * int(req.get("document_crud", 3))
        score -= 5 * int(req.get("relational_depth", 3)) + 6 * int(req.get("enterprise_sso", 1))
        reasons.append("unified auth/database/storage/functions/realtime BaaS")
    elif adapter == "supabase":
        score += 6 * int(req.get("relational_depth", 3)) + 5 * int(req.get("sql_skills", 3)) + 4 * int(req.get("realtime", 2))
        score -= 4 * int(req.get("enterprise_sso", 1))
        reasons.append("Postgres, RLS, realtime, storage, and edge functions")
    elif adapter == "nestjs":
        score += 7 * int(req.get("custom_workflows", 3)) + 5 * int(req.get("service_ownership", 3))
        score -= 4 * int(req.get("time_to_market", 3))
        reasons.append("custom modular service with DI, API, workers, and explicit contracts")
    elif adapter == "keycloak":
        score += 9 * int(req.get("enterprise_sso", 1)) + 7 * int(req.get("mfa", 1)) + 4 * int(req.get("federation", 1))
        score -= 3 * int(req.get("time_to_market", 3))
        reasons.append("OIDC/SAML, MFA, federation, roles, and authorization services")
    return max(0, score), reasons


def select(req: dict) -> dict:
    ranked = []
    for adapter in ADAPTERS:
        s, why = score(adapter, req)
        ranked.append({"adapter": adapter, "score": s, "why": why})
    ranked.sort(key=lambda item: item["score"], reverse=True)
    warnings = []
    if req.get("combine_baas"):
        warnings.append("Do not combine Appwrite and Supabase as co-equal systems of record.")
    if req.get("two_identity_providers"):
        warnings.append("Do not configure two identity owners without an interface-change proposal.")
    return {"requirements": req, "recommendation": ranked[0], "ranked": ranked, "warnings": warnings}


def env_for(adapter: str, name: str) -> str:
    common = f"# Generated for {adapter}; placeholders only. Never commit real secrets.\nAPP_NAME={name}\n"
    values = {
        "appwrite": "APPWRITE_ENDPOINT=https://example.invalid/v1\nAPPWRITE_PROJECT_ID=replace-me\nAPPWRITE_DATABASE_ID=replace-me\nAPPWRITE_API_KEY=server-only-never-android\n",
        "supabase": "SUPABASE_URL=https://example.invalid\nSUPABASE_ANON_KEY=replace-me-public-client-key\nSUPABASE_SERVICE_ROLE_KEY=server-only-never-android\nSUPABASE_DB_URL=postgresql://replace-me\n",
        "nestjs": "API_BASE_URL=https://api.example.invalid\nOIDC_ISSUER=https://id.example.invalid/realms/replace-me\nOIDC_AUDIENCE=replace-me\nDATABASE_URL=postgresql://replace-me\n",
        "keycloak": "KEYCLOAK_BASE_URL=https://id.example.invalid\nKEYCLOAK_REALM=replace-me\nKEYCLOAK_PUBLIC_CLIENT_ID=android-public\nKEYCLOAK_ADMIN_CLIENT_SECRET=server-only-never-android\n",
    }
    return common + values[adapter]


def migration_for(adapter: str) -> str:
    if adapter == "supabase":
        return """-- Review before applying. Supabase/PostgreSQL contract; adjust names and grants.\ncreate table if not exists app_items (id uuid primary key default gen_random_uuid(), tenant_id uuid not null, owner_id uuid not null, created_at timestamptz not null default now());\nalter table app_items enable row level security;\nalter table app_items force row level security;\ncreate policy app_items_tenant_owner on app_items using (tenant_id = (auth.jwt()->>'tenant_id')::uuid and owner_id = auth.uid()) with check (tenant_id = (auth.jwt()->>'tenant_id')::uuid and owner_id = auth.uid());\ncreate index if not exists app_items_tenant_owner_idx on app_items (tenant_id, owner_id);\n"""
    if adapter == "nestjs":
        return """-- NestJS contract only: run through the chosen migration tool, never at module import.\n-- Expand/contract: add nullable columns or new tables, backfill, deploy readers, then enforce constraints in a later release.\ncreate table if not exists app_items (id uuid primary key, tenant_id uuid not null, owner_id uuid not null, created_at timestamptz not null default now());\ncreate index if not exists app_items_tenant_owner_idx on app_items (tenant_id, owner_id);\n"""
    if adapter == "appwrite":
        return """# Appwrite document migration checklist (not SQL execution):\n# 1. Create collection/database IDs in a reviewed deployment step.\n# 2. Define tenant_id and owner_id attributes before documents are written.\n# 3. Apply document permissions; verify cross-tenant reads/writes are denied.\n# 4. Record function/storage deployment IDs and rollback order.\n"""
    return """# Keycloak migration checklist (not realm execution):\n# 1. Provision a version-pinned realm/client export through an idempotent script.\n# 2. Add managed tenant_id attribute and validated protocol mapper.\n# 3. Configure public Android client with authorization code + S256 PKCE.\n# 4. Test issuer, audience, role, revocation, redirect, and federation behavior.\n"""


def android_for(adapter: str) -> str:
    return {
        "appwrite": "Use the pinned Appwrite Android SDK or HTTPS API. Use PKCE/OIDC-compatible sign-in. Only project IDs and public endpoint values may ship in Android; API keys are server-only.\n",
        "supabase": "Use a pinned supabase-kt/community SDK or generated HTTPS client. Use PKCE/deep links. The anon key is not a secret; service_role is server-only and must never ship.\n",
        "nestjs": "Generate a Kotlin client from the reviewed OpenAPI contract or use a versioned hand-written client. Keep auth token storage in the established Android credential layer and never embed backend secrets.\n",
        "keycloak": "Use authorization-code + S256 PKCE with discovery, exact redirect URIs, issuer validation, and secure credential storage. Do not use direct grants or admin clients from Android.\n",
    }[adapter]


def deploy_for(adapter: str) -> str:
    return {
        "appwrite": "Deploy the official Appwrite/container topology as a tested unit; provision database, Redis, storage, workers, functions, and TLS.\n",
        "supabase": "Deploy the pinned Supabase service set as a tested unit; preserve Postgres/RLS, Auth, Realtime, Storage, Edge, gateway, and pooler compatibility.\n",
        "nestjs": "Deploy a stateless Node service with health/readiness, graceful shutdown, database migrations, cache/queue choices, TLS at the edge, and immutable image provenance.\n",
        "keycloak": "Deploy Keycloak with production PostgreSQL, TLS/proxy configuration, cache/HA planning, realm backup, and external rate limiting/WAF. start-dev is not production.\n",
    }[adapter]


def generate(adapter: str, name: str, target: Path, req: dict, force: bool = False) -> None:
    registry = load_registry()["adapters"]
    if adapter not in registry:
        raise ValueError(f"unknown adapter: {adapter}")
    if target.exists() and any(target.iterdir()) and not force:
        raise ValueError(f"refusing to overwrite occupied target: {target}; use a reviewed empty target or --force")
    target.mkdir(parents=True, exist_ok=True)
    info = registry[adapter]
    files = {
        "backend-manifest.json": {"schemaVersion": 1, "adapter": adapter, "name": name, "requirements": req, "source": info, "generatedBy": "backend_workflow.py", "secretsEmbedded": False},
        ".env.example": env_for(adapter, name),
        "android-integration.md": f"# Android integration — {adapter}\n\n{android_for(adapter)}\nThe generated document is a contract; use the established Android application architecture and SDK pinning workflow.\n",
        "deployment/README.md": f"# Deployment contract — {adapter}\n\n{deploy_for(adapter)}\nThis file is guidance, not a deployment claim.\n",
        "migrations/001_initial.sql": migration_for(adapter),
        "tests/integration-contract.md": f"# Integration tests — {adapter}\n\n- Verify adapter health/discovery and pinned version.\n- Verify authentication and expired/incorrect issuer/audience behavior.\n- Verify tenant mismatch and unauthorized access are denied.\n- Verify Android public configuration contains no server/admin secret.\n- Verify migration/deployment rollback procedure before production.\n- Adapter-specific negative tests must remain separate from other adapters.\n",
    }
    for rel, content in files.items():
        path = target / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, dict):
            path.write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")
        else:
            path.write_text(content, encoding="utf-8")


def validate_bundle(bundle: Path) -> list[str]:
    errors = []
    manifest_path = bundle / "backend-manifest.json"
    if not manifest_path.is_file():
        return ["missing backend-manifest.json"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"invalid manifest JSON: {exc}"]
    adapter = manifest.get("adapter")
    if adapter not in ADAPTERS:
        errors.append("manifest adapter is unknown")
    for rel in (".env.example", "android-integration.md", "deployment/README.md", "migrations/001_initial.sql", "tests/integration-contract.md"):
        if not (bundle / rel).is_file(): errors.append(f"missing {rel}")
    combined = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in bundle.rglob("*") if p.is_file())
    if re.search(r"(?:sk_live_|-----BEGIN (?:RSA |EC )?PRIVATE KEY-----|password\s*=\s*['\"][^r])", combined, re.I):
        errors.append("possible embedded secret detected")
    if adapter == "supabase" and "SUPABASE_SERVICE_ROLE_KEY" not in combined:
        errors.append("supabase bundle must document service_role as server-only")
    if adapter == "keycloak" and "S256" not in combined:
        errors.append("keycloak bundle must require S256 PKCE")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("detect"); p.add_argument("--root", type=Path, required=True)
    p = sub.add_parser("select"); p.add_argument("--requirements", type=Path, required=True)
    p = sub.add_parser("generate"); p.add_argument("--adapter", choices=ADAPTERS, required=True); p.add_argument("--name", required=True); p.add_argument("--requirements", type=Path, required=True); p.add_argument("--target", type=Path, required=True); p.add_argument("--force", action="store_true")
    p = sub.add_parser("validate"); p.add_argument("--bundle", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "detect": result = detect(args.root.resolve())
        elif args.command == "select": result = select(requirements(args.requirements))
        elif args.command == "generate":
            req = requirements(args.requirements); generate(args.adapter, args.name, args.target.resolve(), req, args.force); result = {"status": "generated", "adapter": args.adapter, "target": str(args.target.resolve())}
        else:
            errors = validate_bundle(args.bundle.resolve()); result = {"status": "valid" if not errors else "invalid", "errors": errors, "bundle": str(args.bundle.resolve())}
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 0 if result.get("status", "").lower() not in {"invalid"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
