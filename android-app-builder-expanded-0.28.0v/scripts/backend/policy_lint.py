#!/usr/bin/env python3
"""Fast, source-level security lint for NestJS/TypeScript backends.

This complements tests; it cannot prove authorization correctness. It catches the
mistakes that are cheap to detect before runtime:

  * a route decorator without @RequirePermission or @Public nearby;
  * @Public on an admin/internal/private path;
  * tenant header use without a comparison to the verified principal tenant;
  * jwt.decode()/verify without issuer/audience/algorithms;
  * permissive CORS with credentials;
  * `any` request bodies/DTOs.

Usage:
    python3 policy_lint.py --root src [--json] [--fail-on error|warning]

Exit 0 when no findings at/above the threshold; 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROUTE_RE = re.compile(r"@(Get|Post|Put|Patch|Delete|Options|Head)\s*\(")
CONTROLLER_RE = re.compile(r"@Controller\s*\(")
PUBLIC_RE = re.compile(r"@Public\s*\(")
PERMISSION_RE = re.compile(r"@RequirePermission\s*\(")
TENANT_HEADER_RE = re.compile(r"(?:header|headers)\s*[\(\[]\s*['\"]x-tenant-id", re.IGNORECASE)
TENANT_COMPARE_RE = re.compile(r"principal\.tenantId|tenantId\s*(?:===|!==)|tenant_id\s*(?:===|!==)")
JWT_DECODE_RE = re.compile(r"\bjwt\.decode\s*\(")
JWT_VERIFY_RE = re.compile(r"\bjwtVerify\s*\(|\bjwt\.verify\s*\(")
ALGORITHMS_RE = re.compile(r"algorithms\s*:")
ISSUER_RE = re.compile(r"issuer\s*:")
AUDIENCE_RE = re.compile(r"audience\s*:")
CORS_STAR_RE = re.compile(r"origin\s*:\s*['\"]\*['\"]")
ANY_BODY_RE = re.compile(r"@Body\s*\(\s*\)\s*\w+\s*:\s*any\b")


def scan_file(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    findings: list[dict] = []

    def add(line: int, rule: str, severity: str, message: str):
        findings.append({"file": str(path), "line": line, "rule": rule, "severity": severity, "message": message})

    class_public = False
    class_permission = False
    for i, line in enumerate(lines):
        if CONTROLLER_RE.search(line):
            window = "\n".join(lines[max(0, i - 8):i + 2])
            class_public = bool(PUBLIC_RE.search(window))
            class_permission = bool(PERMISSION_RE.search(window))
        if PUBLIC_RE.search(line) and not class_public:
            controller_window = "\n".join(lines[max(0, i - 8):i + 2])
            controller_match = CONTROLLER_RE.search(controller_window)
            controller_path = ""
            if controller_match:
                tail = controller_window[controller_match.end():]
                quoted = re.match(r"\s*['\"]([^'\"]+)['\"]", tail)
                controller_path = quoted.group(1) if quoted else ""
            if any(word in controller_path.lower() for word in ("admin", "internal", "private", "billing", "outbox")):
                add(i + 1, "public-sensitive-route", "error", "@Public appears on a sensitive/admin route")

    for i, line in enumerate(lines):
        if not ROUTE_RE.search(line):
            continue
        window = "\n".join(lines[max(0, i - 12):i + 8])
        if not (PERMISSION_RE.search(window) or PUBLIC_RE.search(window) or class_permission or class_public):
            add(i + 1, "route-without-policy", "error", "route has no @RequirePermission or @Public declaration")
    if class_public:
        controller_line = next((i + 1 for i, line in enumerate(lines) if CONTROLLER_RE.search(line)), 1)
        add(controller_line, "public-controller", "warning", "controller is @Public; verify every route is intentionally public")

    if TENANT_HEADER_RE.search(text) and not TENANT_COMPARE_RE.search(text):
        add(1, "tenant-header-unchecked", "error", "uses X-Tenant-Id without comparing to the verified principal tenant")

    for i, line in enumerate(lines):
        if JWT_DECODE_RE.search(line):
            add(i + 1, "jwt-decode", "error", "jwt.decode() does not verify a signature; use a verifier with JWKS")
        if JWT_VERIFY_RE.search(line):
            window = "\n".join(lines[i:i + 20])
            missing = [name for name, pattern in (("issuer", ISSUER_RE), ("audience", AUDIENCE_RE), ("algorithms", ALGORITHMS_RE)) if not pattern.search(window)]
            if missing:
                add(i + 1, "jwt-verify-options", "error", f"verify() lacks explicit {', '.join(missing)}")

    if CORS_STAR_RE.search(text) and "credentials" in text.lower():
        add(1, "cors-wildcard-credentials", "error", "wildcard CORS with credentials is unsafe")

    for i, line in enumerate(lines):
        if ANY_BODY_RE.search(line):
            add(i + 1, "any-body", "warning", "request body typed as any bypasses validation/allow-listing")

    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-on", choices=["error", "warning", "none"], default="error")
    args = parser.parse_args(argv)

    if not args.root.exists():
        parser.error(f"root not found: {args.root}")
    files = [args.root] if args.root.is_file() else sorted(args.root.rglob("*.ts"))
    findings = []
    for path in files:
        findings.extend(scan_file(path))

    if args.json:
        print(json.dumps({"root": str(args.root), "files": len(files), "findings": findings}, indent=2))
    else:
        print(f"scanned {len(files)} TypeScript file(s); {len(findings)} finding(s)")
        for f in findings:
            print(f"{f['severity'].upper()} {f['file']}:{f['line']} [{f['rule']}] {f['message']}")

    if args.fail_on == "none":
        return 0
    threshold = {"warning": {"warning", "error"}, "error": {"error"}}[args.fail_on]
    return 1 if any(f["severity"] in threshold for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
