#!/usr/bin/env python3
"""Validate the expanded skill pack before shipping.

Checks:
  * SKILL.md exists and has YAML frontmatter with `name` and `description`.
  * Every relative Markdown link in SKILL.md and references/ui-ux/*.md resolves.
  * Every .py file under scripts/ compiles (py_compile).
  * Every .json asset parses.
  * Required domain files exist (docs, templates, agents, evals, reference app modules).
  * references/source-manifest.json entries point at files that exist.
  * No leftover scaffold placeholders (__PACKAGE__, TODO(agent)) in shipped docs/templates
    except inside *.tmpl files, where they are intentional.

Usage:
    python3 validate_pack.py --skill /path/to/skill [--strict]

Exit codes: 0 = ok, 1 = problems (in --strict) or always, 2 = usage error.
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
    "EVOLUTION.md",
    "CHANGELOG.md",
    "references/ui-ux/README.md",
    "references/ui-ux/01-architecture.md",
    "references/ui-ux/02-screen-generation.md",
    "references/ui-ux/06-accessibility.md",
    "references/ui-ux/13-repository-evidence.md",
    "scripts/ui_ux/generate_theme.py",
    "scripts/ui_ux/a11y_static_audit.py",
    "scripts/ui_ux/scaffold_screen.py",
    "assets/ui-ux/templates/feature-module/build.gradle.kts.tmpl",
    "assets/ui-ux/reference-app/settings.gradle.kts",
    "assets/ui-ux/reference-app/app/src/main/kotlin/com/threadline/app/ThreadlineApp.kt",
    "assets/ui-ux/tokens/m3-color-spec-2021.json",
    "evals/ui-ux/cases.json",
]


def check_frontmatter(skill: Path, problems: list[str]) -> None:
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---"):
        problems.append("SKILL.md: missing YAML frontmatter")
        return
    end = text.find("\n---", 3)
    if end == -1:
        problems.append("SKILL.md: unterminated frontmatter")
        return
    front = text[3:end]
    for key in ("name:", "description:"):
        if key not in front:
            problems.append(f"SKILL.md: frontmatter missing {key}")


def check_links(skill: Path, problems: list[str]) -> int:
    checked = 0
    documents = [skill / "SKILL.md", *sorted((skill / "references/ui-ux").glob("*.md"))]
    for document in documents:
        if not document.exists():
            continue
        text = document.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            resolved = (document.parent / unquote(path)).resolve()
            checked += 1
            if not resolved.exists():
                problems.append(f"{document.relative_to(skill)}: broken link -> {target}")
    return checked


def check_scripts(skill: Path, problems: list[str]) -> int:
    compiled = 0
    with tempfile.TemporaryDirectory() as cache:
        for script in sorted((skill / "scripts").rglob("*.py")):
            try:
                py_compile.compile(str(script), cfile=str(Path(cache) / (script.stem + ".pyc")), doraise=True)
                compiled += 1
            except py_compile.PyCompileError as error:
                problems.append(f"{script.relative_to(skill)}: {error.msg}")
    return compiled


def check_json(skill: Path, problems: list[str]) -> int:
    parsed = 0
    for asset in sorted((skill / "assets").rglob("*.json")):
        try:
            json.loads(asset.read_text(encoding="utf-8"))
            parsed += 1
        except json.JSONDecodeError as error:
            problems.append(f"{asset.relative_to(skill)}: invalid JSON ({error})")
    return parsed


def check_required(skill: Path, problems: list[str]) -> None:
    for relative in REQUIRED:
        if not (skill / relative).exists():
            problems.append(f"missing required file: {relative}")


def check_manifest(skill: Path, problems: list[str]) -> None:
    manifest = skill / "references/source-manifest.json"
    if not manifest.exists():
        problems.append("references/source-manifest.json: missing")
        return
    data = json.loads(manifest.read_text(encoding="utf-8"))
    entries = data if isinstance(data, list) else data.get("files", [])
    missing = 0
    for entry in entries:
        relative = entry.get("path") if isinstance(entry, dict) else entry
        if not relative:
            continue
        if not (skill / "references/source-materials" / relative).exists():
            missing += 1
            if missing <= 5:
                problems.append(f"source-manifest entry not found: {relative}")
    if missing > 5:
        problems.append(f"… and {missing - 5} more missing source-manifest entries")


def check_placeholders(skill: Path, problems: list[str]) -> None:
    for document in sorted((skill / "references/ui-ux").glob("*.md")):
        text = document.read_text(encoding="utf-8")
        for marker in ("__PACKAGE__", "__Screen__", "TODO(agent)"):
            if marker in text:
                problems.append(f"{document.relative_to(skill)}: leftover placeholder {marker}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--skill", required=True, type=Path)
    parser.add_argument("--strict", action="store_true", help="exit 1 when any problem is found")
    args = parser.parse_args(argv)

    if not (args.skill / "SKILL.md").exists():
        parser.error(f"not a skill directory (no SKILL.md): {args.skill}")

    problems: list[str] = []
    check_frontmatter(args.skill, problems)
    links = check_links(args.skill, problems)
    scripts = check_scripts(args.skill, problems)
    json_files = check_json(args.skill, problems)
    check_required(args.skill, problems)
    check_manifest(args.skill, problems)
    check_placeholders(args.skill, problems)

    print(f"skill: {args.skill}")
    print(f"markdown links checked: {links}")
    print(f"python scripts compiled: {scripts}")
    print(f"json assets parsed: {json_files}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1 if args.strict else 0
    print("\nOK: pack is internally consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
