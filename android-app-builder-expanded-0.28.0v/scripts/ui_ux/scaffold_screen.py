#!/usr/bin/env python3
"""Scaffold a new feature module (MVI contract + ViewModel + stateless screen + route + tests)
from the templates in `assets/ui-ux/templates/feature-module`.

The generated module is intentionally boring: it compiles, it has loading/empty/error/content
states, it ships English + Arabic strings, and it has a ViewModel test and a Robolectric screen
test. From there an agent (or a human) replaces the `items: List<String>` placeholder with the
real domain model.

Usage:
    python3 scaffold_screen.py --name profile --package com.example.feature.profile \
        --project /path/to/threadline [--templates path] [--no-tests] [--force]

What it does:
  1. Renders every *.tmpl file (path and content placeholders) into
     `<project>/feature/<name>/`.
  2. Appends `include(":feature:<name>")` to settings.gradle.kts when missing.
  3. Prints every created file, or fails before writing anything if a file exists
     (unless --force).

Exit codes: 0 = success, 1 = refused (existing files), 2 = usage error.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z][a-z0-9_]*$")
PACKAGE_RE = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$")

DEFAULT_TEMPLATES = Path(__file__).resolve().parents[2] / "assets/ui-ux/templates/feature-module"


def render(text: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        text = text.replace(key, value)
    return text


def plan(project: Path, templates: Path, name: str, package: str) -> list[tuple[Path, str]]:
    screen = name[:1].upper() + name[1:]
    package_path = package.replace(".", "/")
    values = {
        "__PACKAGE__": package,
        "__packagePath__": package_path,
        "__Screen__": screen,
        "__screen__": name,
        "__feature__": name,
        "__ProjectName__": project.name,
    }
    module_dir = project / "feature" / name
    files: list[tuple[Path, str]] = []
    for template in sorted(templates.rglob("*.tmpl")):
        relative = template.relative_to(templates).as_posix()
        relative = relative[: -len(".tmpl")]
        relative = render(relative, values)
        content = render(template.read_text(encoding="utf-8"), values)
        files.append((module_dir / relative, content))
    return files


def ensure_included(settings: Path, module: str) -> bool:
    text = settings.read_text(encoding="utf-8")
    needle = f'include("{module}")'
    if needle in text:
        return False
    if not text.endswith("\n"):
        text += "\n"
    settings.write_text(text + needle + "\n", encoding="utf-8")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--name", required=True, help="feature name, lowercase (e.g. profile)")
    parser.add_argument("--package", required=True, help="Kotlin package (e.g. com.example.feature.profile)")
    parser.add_argument("--project", required=True, type=Path, help="Gradle project root")
    parser.add_argument("--templates", type=Path, default=DEFAULT_TEMPLATES)
    parser.add_argument("--no-tests", action="store_true", help="skip src/test files")
    parser.add_argument("--force", action="store_true", help="overwrite existing files")
    args = parser.parse_args(argv)

    if not NAME_RE.match(args.name):
        parser.error("--name must match ^[a-z][a-z0-9_]*$")
    if not PACKAGE_RE.match(args.package):
        parser.error("--package must be a lowercase dotted Kotlin package")
    if not (args.project / "settings.gradle.kts").exists():
        parser.error(f"--project has no settings.gradle.kts: {args.project}")
    if not args.templates.is_dir():
        parser.error(f"--templates is not a directory: {args.templates}")

    files = plan(args.project, args.templates, args.name, args.package)
    if args.no_tests:
        files = [(path, content) for path, content in files if "/src/test/" not in path.as_posix()]
    if not files:
        parser.error("no templates found")

    existing = [path for path, _ in files if path.exists()]
    if existing and not args.force:
        for path in existing:
            print(f"refusing to overwrite: {path}", file=sys.stderr)
        return 1

    for path, content in files:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"created {path}")

    module = f":feature:{args.name}"
    if ensure_included(args.project / "settings.gradle.kts", module):
        print(f"settings.gradle.kts: added include(\"{module}\")")

    print(f"\nNext: gradle :feature:{args.name}:assembleDebug && "
          f"gradle :feature:{args.name}:testDebugUnitTest -Probolectric.dependency.dir=<dir>")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
