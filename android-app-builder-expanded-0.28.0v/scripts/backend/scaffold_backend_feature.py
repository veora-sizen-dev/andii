#!/usr/bin/env python3
"""Scaffold a tenant-scoped NestJS feature module from the pack templates.

The generated code is intentionally a starting point: it has a controller with
permission metadata, a tenant-scoped service, a DTO, a module and two unit tests.
Replace the in-memory map with a real repository and keep the security invariants.

Usage:
    python3 scaffold_backend_feature.py --name Invoice --route invoices \
      --permission invoices:read --target src/invoices
    python3 scaffold_backend_feature.py ... --dry-run
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TEMPLATES = {
    "feature.module.ts.tmpl": "{name}.module.ts",
    "feature.controller.ts.tmpl": "{name}.controller.ts",
    "feature.service.ts.tmpl": "{name}.service.ts",
    "feature.types.ts.tmpl": "{name}.types.ts",
    "feature.service.spec.ts.tmpl": "{name}.service.spec.ts",
}
NAME_RE = re.compile(r"^[A-Z][A-Za-z0-9]{1,62}$")
ROUTE_RE = re.compile(r"^[a-z][a-z0-9-]{1,62}$")
PERMISSION_RE = re.compile(r"^[a-z][a-z0-9_-]*:[a-z][a-z0-9_-]*$")


def render(template: str, name: str, route: str, permission: str) -> str:
    lower = name[0].lower() + name[1:]
    return (
        template.replace("__Name__", name)
        .replace("__name__", lower)
        .replace("__route__", route)
        .replace("__permission__", permission)
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--name", required=True, help="PascalCase resource name, e.g. Invoice")
    parser.add_argument("--route", required=True, help="lowercase/kebab route, e.g. invoices")
    parser.add_argument("--permission", required=True, help="permission string, e.g. invoices:read")
    parser.add_argument("--target", required=True, type=Path)
    parser.add_argument("--templates", type=Path, default=Path(__file__).resolve().parents[2] / "assets/backend/templates/feature-module")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true", help="overwrite existing generated files")
    args = parser.parse_args(argv)

    if not NAME_RE.match(args.name):
        parser.error("--name must be PascalCase, 2-63 chars, start with a letter")
    if not ROUTE_RE.match(args.route):
        parser.error("--route must be lowercase/kebab, 2-63 chars")
    if not PERMISSION_RE.match(args.permission):
        parser.error("--permission must look like resource:action")

    templates_dir = args.templates
    missing = [name for name in TEMPLATES if not (templates_dir / name).is_file()]
    if missing:
        parser.error(f"missing templates in {templates_dir}: {', '.join(missing)}")

    lower = args.name[0].lower() + args.name[1:]
    outputs: list[tuple[Path, str]] = []
    for template_name, output_pattern in TEMPLATES.items():
        content = render((templates_dir / template_name).read_text(encoding="utf-8"), args.name, args.route, args.permission)
        if "__" in content and any(token in content for token in ("__Name__", "__name__", "__route__", "__permission__")):
            parser.error(f"unreplaced placeholder in {template_name}")
        outputs.append((args.target / output_pattern.format(name=lower), content))

    conflicts = [str(path) for path, _ in outputs if path.exists() and not args.force]
    if conflicts:
        parser.error("refusing to overwrite existing files (use --force only after review): " + ", ".join(conflicts))

    for path, content in outputs:
        print(f"{'would write' if args.dry_run else 'write'} {path}")
        if not args.dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print(f"{len(outputs)} file(s) for {args.name} ({args.permission})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
