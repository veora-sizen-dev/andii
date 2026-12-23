#!/usr/bin/env python3
"""Check the optional agent-intelligence pack without installing SDKs or calling providers."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROVIDERS = {"langgraph", "agno", "llama_index", "litellm", "langfuse", "openai_agents"}
REQUIRED = [
    "references/agent-intelligence/README.md",
    "references/agent-intelligence/security.md",
    "references/agent-intelligence/registry.json",
    "references/agent-intelligence/adapters/README.md",
    "references/agent-intelligence/adapters/adapter-record.schema.json",
    "references/agent-intelligence/adapters/langgraph.md",
    "references/agent-intelligence/adapters/agno.md",
    "references/agent-intelligence/adapters/llama_index.md",
    "references/agent-intelligence/adapters/litellm.md",
    "references/agent-intelligence/adapters/langfuse.md",
    "references/agent-intelligence/adapters/openai_agents.md",
    "assets/agent-intelligence/agents/android-agent-architect.md",
    "assets/agent-intelligence/agents/agent-tool-security-reviewer.md",
    "scripts/agent_intelligence/agent_workflow.py",
    "evals/agent-intelligence/cases.json",
    "tests/agent_intelligence/test_safety.py",
    "tests/agent_intelligence/test_agent_workflow.py",
]


def validate(skill: Path) -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (skill / rel).is_file():
            errors.append(f"missing required file: {rel}")
    registry_path = skill / "references/agent-intelligence/registry.json"
    if not registry_path.is_file():
        return errors
    try:
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return errors + [f"registry JSON invalid: {exc}"]
    entries = registry.get("providers", {})
    if set(entries) != PROVIDERS:
        errors.append(f"registry providers differ from requested set: {sorted(entries)}")
    for key, item in entries.items():
        for field in ("package", "version", "license", "python_requires", "runtime", "capabilities", "install", "environment", "markers", "example", "summary", "sources", "verified_on", "verified_capabilities", "limitations", "report"):
            if not item.get(field):
                errors.append(f"{key}: missing registry field {field}")
        version = str(item.get("version", ""))
        if not re.search(r"\d+\.\d+", version):
            errors.append(f"{key}: version is not a concrete release: {version}")
        if not item.get("sources") or any(not url.startswith("https://") for url in item.get("sources", [])):
            errors.append(f"{key}: source evidence must use HTTPS URLs")
        if item.get("example") and not (skill / item["example"]).is_file():
            errors.append(f"{key}: missing runnable example {item['example']}")
        if not item.get("install") or any("==" not in dependency for dependency in item.get("install", [])):
            errors.append(f"{key}: direct integration dependencies must be pinned")
        if item.get("report") and not (skill / item["report"]).is_file():
            errors.append(f"{key}: missing per-provider report {item['report']}")
        if item.get("sources") and any(not url.startswith("https://") for url in item["sources"]):
            errors.append(f"{key}: source evidence must be HTTPS")
    evals = skill / "evals/agent-intelligence/cases.json"
    if evals.is_file():
        try:
            json.loads(evals.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"evaluation JSON invalid: {exc}")
    for path in sorted((skill / "assets/agent-intelligence").rglob("*.py")) + sorted((skill / "scripts/agent_intelligence").glob("*.py")):
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except (SyntaxError, UnicodeDecodeError) as exc:
            errors.append(f"Python syntax error in {path.relative_to(skill)}: {exc}")
    docs = [skill / "SKILL.md", *sorted((skill / "references/agent-intelligence").rglob("*.md"))]
    link_re = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
    for doc in docs:
        if not doc.is_file():
            continue
        for target in link_re.findall(doc.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = target.split("#", 1)[0]
            if rel and not (doc.parent / rel).resolve().exists():
                errors.append(f"{doc.relative_to(skill)}: broken link -> {target}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    skill = args.skill.resolve()
    problems = validate(skill)
    print(f"skill: {skill}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("OK: agent-intelligence registry, links and Python sources are internally consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
