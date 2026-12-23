#!/usr/bin/env python3
"""Inspect a local repository and emit a compact, evidence-oriented JSON report.

This is a deterministic inventory, not a code review: it records the pinned commit,
license, manifests, languages, test/example/doc counts and notable files so that a
repository claim can be traced back to a real checkout.

Usage:
    python3 inspect_repository.py --repo /path/to/repo [--json-out report.json]
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", "target", "vendor", ".gradle",
    ".idea", ".venv", "venv", "__pycache__", "coverage", ".next", ".cache",
}
LANG_BY_EXT = {
    ".php": "PHP", ".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript",
    ".jsx": "JavaScript", ".java": "Java", ".kt": "Kotlin", ".kts": "Kotlin",
    ".py": "Python", ".go": "Go", ".rs": "Rust", ".rb": "Ruby", ".cs": "C#",
    ".sql": "SQL", ".sh": "Shell", ".md": "Markdown", ".yml": "YAML", ".yaml": "YAML",
    ".json": "JSON", ".toml": "TOML", ".xml": "XML", ".gradle": "Gradle",
}
MANIFESTS = [
    "package.json", "composer.json", "pom.xml", "build.gradle", "build.gradle.kts",
    "settings.gradle", "settings.gradle.kts", "go.mod", "Cargo.toml", "pyproject.toml",
    "requirements.txt", "Gemfile", "docker-compose.yml", "docker-compose.yaml",
]
LICENSE_NAMES = ["LICENSE", "LICENSE.txt", "LICENSE.md", "COPYING", "NOTICE"]


def run_git(repo: Path, *args: str) -> str | None:
    try:
        return subprocess.run(
            ["git", "-C", str(repo), *args],
            check=True, capture_output=True, text=True, timeout=20,
        ).stdout.strip()
    except (subprocess.SubprocessError, FileNotFoundError):
        return None


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def manifest_summary(repo: Path) -> dict:
    found = {}
    for name in MANIFESTS:
        path = repo / name
        if not path.is_file():
            continue
        data = read_json(path)
        if isinstance(data, dict):
            found[name] = {
                "name": data.get("name"),
                "version": data.get("version"),
                "license": data.get("license"),
                "dependencies": len(data.get("dependencies", {}) or {}),
                "devDependencies": len(data.get("devDependencies", {}) or {}),
            }
        else:
            found[name] = {"bytes": path.stat().st_size}
    return found


def license_summary(repo: Path) -> dict:
    for name in LICENSE_NAMES:
        path = repo / name
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            first = next((line.strip() for line in text.splitlines() if line.strip()), "")
            kind = "unknown"
            lower = text.lower()
            if "apache license" in lower:
                kind = "Apache-2.0"
            elif "mit license" in lower or "permission is hereby granted, free of charge" in lower:
                kind = "MIT"
            elif "redistribution and use in source and binary forms" in lower:
                kind = "BSD"
            elif "gnu general public license" in lower:
                kind = "GPL"
            return {"file": name, "kind": kind, "firstLine": first[:200], "bytes": len(text)}
    return {"file": None, "kind": "missing"}


def walk_files(repo: Path, max_files: int):
    count = 0
    for root, dirs, files in os.walk(repo):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            yield Path(root) / name
            count += 1
            if count >= max_files:
                return


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--json-out", type=Path)
    parser.add_argument("--max-files", type=int, default=20000)
    args = parser.parse_args(argv)

    repo = args.repo.resolve()
    if not repo.is_dir():
        parser.error(f"not a directory: {repo}")

    languages: Counter[str] = Counter()
    tests = examples = docs = total = 0
    notable: list[str] = []
    for path in walk_files(repo, args.max_files):
        total += 1
        rel = path.relative_to(repo).as_posix()
        languages[LANG_BY_EXT.get(path.suffix.lower(), "Other")] += 1
        low = rel.lower()
        if any(part in low for part in ("/test", "/tests", "spec.", "_test.", ".test.")):
            tests += 1
        if any(part in low for part in ("/example", "/examples", "/sample", "/samples")):
            examples += 1
        if path.suffix.lower() in {".md", ".adoc", ".rst"}:
            docs += 1
        if rel in {
            "README.md", "README.adoc", "LICENSE", "LICENSE.txt", "docker/docker-compose.yml",
            "package.json", "composer.json", "pom.xml",
        }:
            notable.append(rel)

    report = {
        "repository": {
            "path": str(repo),
            "remote": run_git(repo, "remote", "get-url", "origin"),
            "commit": run_git(repo, "rev-parse", "HEAD"),
            "branch": run_git(repo, "rev-parse", "--abbrev-ref", "HEAD"),
            "dirty": bool(run_git(repo, "status", "--porcelain")),
        },
        "license": license_summary(repo),
        "manifests": manifest_summary(repo),
        "files": {
            "totalScanned": total,
            "tests": tests,
            "examples": examples,
            "docs": docs,
            "byLanguage": dict(languages.most_common()),
        },
        "notableFiles": sorted(set(notable)),
        "maxFiles": args.max_files,
        "truncated": total >= args.max_files,
    }
    text = json.dumps(report, indent=2) + "\n"
    if args.json_out:
        args.json_out.write_text(text, encoding="utf-8")
        print(f"wrote {args.json_out}")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
