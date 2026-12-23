#!/usr/bin/env python3
"""Validate the Backend Engineering pack before shipping.

Checks:
  * required docs, blueprints, repository evidence, scripts, agents, templates and
    reference implementations exist;
  * relative Markdown links resolve;
  * every Python script compiles;
  * every JSON asset parses and the runtime evidence has 0 failures;
  * captured test evidence contains the expected pass counts;
  * no leftover doc placeholders (templates may contain __Name__ etc.);
  * the reference service build script uses the production tsconfig.

Usage:
    python3 validate_backend_pack.py --skill /path/to/skill [--strict]

Exit 0 = OK; 1 = problems (strict) or always; 2 = usage error.
"""

from __future__ import annotations

import argparse
import json
import py_compile
import re
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

REQUIRED = [
    "SKILL.md",
    "references/backend/README.md",
    *[f"references/backend/{i:02d}-{name}.md" for i, name in [
        (1, "service-architecture"), (2, "baas-selection"), (3, "api-design"),
        (4, "identity-oauth-oidc"), (5, "authorization-rbac-abac"), (6, "multi-tenancy"),
        (7, "realtime-events"), (8, "serverless-functions"), (9, "storage"),
        (10, "rate-limits-resilience"), (11, "api-versioning"), (12, "scalability-deployment"),
        (13, "security-testing"), (14, "observability"), (15, "data-modeling-migrations"),
        (16, "specialist-workflows"), (17, "quality-scorecard"), (18, "limitations"),
    ]],
    "references/backend/repositories/appwrite.md",
    "references/backend/repositories/supabase.md",
    "references/backend/repositories/nestjs.md",
    "references/backend/repositories/keycloak.md",
    "references/backend/repositories/evidence.json",
    "references/backend/adapters/README.md",
    "references/backend/adapters/registry.json",
    "references/backend/blueprints/README.md",
    "references/backend/blueprints/baas-first.md",
    "references/backend/blueprints/modular-monolith.md",
    "references/backend/blueprints/identity-federation.md",
    "references/backend/blueprints/event-driven.md",
    "references/backend/blueprints/composition-matrix.md",
    "scripts/backend/inspect_repository.py",
    "scripts/backend/verify_repository_evidence.py",
    "scripts/backend/selection_advisor.py",
    "scripts/backend/policy_lint.py",
    "scripts/backend/openapi_lint.py",
    "scripts/backend/jwt_conformance.py",
    "scripts/backend/scaffold_backend_feature.py",
    "scripts/backend/backend_workflow.py",
    "scripts/backend/validate_backend_pack.py",
    "assets/backend/agents/backend-architect.md",
    "assets/backend/agents/identity-security-engineer.md",
    "assets/backend/agents/tenancy-data-engineer.md",
    "assets/backend/agents/api-realtime-engineer.md",
    "assets/backend/agents/sre-reliability-engineer.md",
    "assets/backend/templates/feature-module/feature.controller.ts.tmpl",
    "assets/backend/reference-service/package.json",
    "assets/backend/reference-service/src/main.ts",
    "assets/backend/reference-service/test/helpers.ts",
    "assets/backend/reference-service/evidence/vitest.txt",
    "assets/backend/reference-sql/schema.sql",
    "assets/backend/reference-sql/test_rls.py",
    "assets/backend/reference-sql/evidence/rls-tests.txt",
    "assets/backend/keycloak/setup_realm.py",
    "assets/backend/keycloak/runtime_checks.py",
    "assets/backend/keycloak/runtime-evidence.json",
    "evals/backend/cases.json",
]


def check_links(skill: Path, problems: list[str]) -> int:
    checked = 0
    documents = [skill / "SKILL.md", *sorted((skill / "references/backend").rglob("*.md"))]
    for document in documents:
        if not document.exists():
            continue
        for target in LINK_RE.findall(document.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            checked += 1
            if not (document.parent / unquote(path)).resolve().exists():
                problems.append(f"{document.relative_to(skill)}: broken link -> {target}")
    return checked


def check_scripts(skill: Path, problems: list[str]) -> int:
    compiled = 0
    with tempfile.TemporaryDirectory() as cache:
        for script in sorted((skill / "scripts/backend").glob("*.py")):
            try:
                py_compile.compile(str(script), cfile=str(Path(cache) / (script.stem + ".pyc")), doraise=True)
                compiled += 1
            except py_compile.PyCompileError as error:
                problems.append(f"{script.relative_to(skill)}: {error.msg}")
    return compiled


def check_json(skill: Path, problems: list[str]) -> int:
    parsed = 0
    for asset in sorted((skill / "assets/backend").rglob("*.json")) + sorted((skill / "evals/backend").glob("*.json")):
        try:
            json.loads(asset.read_text(encoding="utf-8"))
            parsed += 1
        except json.JSONDecodeError as error:
            problems.append(f"{asset.relative_to(skill)}: invalid JSON ({error})")
    return parsed


def check_runtime_evidence(skill: Path, problems: list[str]) -> None:
    path = skill / "assets/backend/keycloak/runtime-evidence.json"
    if not path.exists():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    summary = data.get("summary", {})
    if summary.get("failed", 1) != 0 or summary.get("passed") != summary.get("total"):
        problems.append(f"keycloak runtime evidence has failures: {summary}")
    if summary.get("total", 0) < 12:
        problems.append(f"keycloak runtime evidence has fewer than 12 checks: {summary}")


def check_test_evidence(skill: Path, problems: list[str]) -> None:
    vitest = skill / "assets/backend/reference-service/evidence/vitest.txt"
    if vitest.exists() and "55 passed" not in vitest.read_text(encoding="utf-8"):
        problems.append("vitest evidence does not show 55 passed")
    rls = skill / "assets/backend/reference-sql/evidence/rls-tests.txt"
    if rls.exists() and "11 passed" not in rls.read_text(encoding="utf-8"):
        problems.append("RLS evidence does not show 11 passed")


def check_placeholders(skill: Path, problems: list[str]) -> None:
    for document in sorted((skill / "references/backend").rglob("*.md")):
        text = document.read_text(encoding="utf-8")
        for marker in ("__Name__", "__name__", "__route__", "__permission__", "TODO(agent)"):
            if marker in text:
                problems.append(f"{document.relative_to(skill)}: leftover placeholder {marker}")


def check_build_script(skill: Path, problems: list[str]) -> None:
    path = skill / "assets/backend/reference-service/package.json"
    if not path.exists():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    build = data.get("scripts", {}).get("build", "")
    if "tsconfig.build.json" not in build:
        problems.append(f"reference-service build script does not use tsconfig.build.json: {build!r}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--skill", required=True, type=Path)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)

    if not (args.skill / "SKILL.md").exists():
        parser.error(f"not a skill directory (no SKILL.md): {args.skill}")

    problems: list[str] = []
    for relative in REQUIRED:
        if not (args.skill / relative).exists():
            problems.append(f"missing required file: {relative}")
    links = check_links(args.skill, problems)
    scripts = check_scripts(args.skill, problems)
    json_files = check_json(args.skill, problems)
    check_runtime_evidence(args.skill, problems)
    check_test_evidence(args.skill, problems)
    check_placeholders(args.skill, problems)
    check_build_script(args.skill, problems)

    print(f"skill: {args.skill}")
    print(f"markdown links checked: {links}")
    print(f"python scripts compiled: {scripts}")
    print(f"json assets parsed: {json_files}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1 if args.strict else 0
    print("\nOK: backend pack is internally consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
