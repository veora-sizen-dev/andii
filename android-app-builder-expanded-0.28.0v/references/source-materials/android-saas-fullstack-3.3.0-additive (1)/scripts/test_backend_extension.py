#!/usr/bin/env python3
"""Deterministic static checks for the additive backend reference package."""
import argparse
import sys
from pathlib import Path

REQUIRED = {
    "references/backend-architecture.md": [
        "BaaS", "NestJS", "Keycloak", "Appwrite", "Supabase", "Multi-tenancy",
        "OAuth2/OIDC", "GraphQL", "Realtime", "Storage", "rate limit", "deployment",
    ],
    "references/backend-implementation-recipes.md": [
        "@Controller", "row level security", "PKCE", "signed", "Retry-After",
        "outbox", "cross-tenant", "service-role",
    ],
    "references/backend-repository-evidence.md": [
        "Appwrite", "Supabase", "NestJS", "Keycloak", "LICENSE", "Limits",
        "commit", "Use status", "Visited",
    ],
    "references/backend-specialist-workflows.md": [
        "backend-data", "security-reviewer", "testing-release", "tenant",
        "Handoff contract", "cross-tenant",
    ],
    "references/backend-quality-scorecard.md": [
        "Engineering quality", "Operational efficiency", "95/100", "Remaining limitations",
    ],
}

def run(root: Path) -> int:
    errors = []
    skill = root / "SKILL.md"
    skill_text = skill.read_text(encoding="utf-8") if skill.exists() else ""
    for link in ("backend-architecture.md", "backend-implementation-recipes.md", "backend-specialist-workflows.md"):
        if link not in skill_text:
            errors.append(f"SKILL.md does not link {link}")
    for rel, terms in REQUIRED.items():
        path = root / rel
        if not path.is_file():
            errors.append(f"missing {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for term in terms:
            if term.lower() not in text.lower():
                errors.append(f"{rel} missing required term: {term}")
    evidence = (root / "references/backend-repository-evidence.md").read_text(encoding="utf-8")
    urls = ["github.com/appwrite/appwrite", "github.com/supabase/supabase", "github.com/nestjs/nest", "github.com/keycloak/keycloak"]
    for url in urls:
        if url not in evidence:
            errors.append(f"evidence missing repository URL: {url}")
    if "No repository was installed or copied" not in evidence:
        errors.append("repository use boundary is not explicit")
    if errors:
        print("FAIL: backend extension checks")
        for item in errors:
            print(" -", item)
        return 1
    print(f"PASS: backend extension static checks ({len(REQUIRED)} guides, {sum(map(len, REQUIRED.values())) + len(urls) + 4} assertions)")
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    raise SystemExit(run(parser.parse_args().root.resolve()))
