#!/usr/bin/env python3
"""Lint an OpenAPI 3.x document for mobile/backend contract hygiene.

Checks:
  * OpenAPI 3.x, versioned paths, operationId/summary on every operation;
  * declared security schemes and per-operation security;
  * success response plus documented 401/403/429 on secured operations;
  * requestBody on POST/PUT/PATCH, no wildcard JSON media type;
  * path parameters declared and required;
  * Idempotency-Key documented on POST operations that create resources.

Usage:
    python3 openapi_lint.py --spec http://localhost:3100/v1/openapi.json
    python3 openapi_lint.py --spec openapi.json --json --fail-on error
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

METHODS = {"get", "put", "post", "delete", "patch", "options", "head", "trace"}
VERSION_RE = re.compile(r"^/v[0-9]+(?:/|$)")
PROBE_PATHS = {"/health", "/health/live", "/health/ready", "/healthz", "/readyz"}


def load_spec(source: str) -> dict:
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=15) as resp:
            return json.loads(resp.read())
    path = Path(source)
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yaml", ".yml"}:
        try:
            import yaml  # type: ignore
        except ImportError as exc:
            raise SystemExit("YAML spec requires PyYAML; use JSON or install pyyaml") from exc
        return yaml.safe_load(text)
    return json.loads(text)


def resolve_ref(spec: dict, ref: str):
    node = spec
    for part in ref.lstrip("#/").split("/"):
        node = node[part]
    return node


def lint(spec: dict) -> list[dict]:
    findings: list[dict] = []

    def add(pointer: str, rule: str, severity: str, message: str):
        findings.append({"pointer": pointer, "rule": rule, "severity": severity, "message": message})

    version = str(spec.get("openapi", ""))
    if not version.startswith("3."):
        add("#/openapi", "openapi-version", "error", f"expected OpenAPI 3.x, got {version!r}")

    schemes = spec.get("components", {}).get("securitySchemes", {})
    global_security = spec.get("security")
    if not schemes:
        add("#/components/securitySchemes", "security-schemes", "error", "no security schemes declared")

    paths = spec.get("paths", {})
    if not paths:
        add("#/paths", "paths", "error", "no paths declared")

    operations = [
        operation
        for item in paths.values() if isinstance(item, dict)
        for method, operation in item.items()
        if method.lower() in METHODS and isinstance(operation, dict)
    ]
    # Per-operation security is valid OpenAPI. Only warn when neither the
    # document nor any operation declares a requirement.
    if not global_security and not any(op.get("security") for op in operations):
        add("#/security", "global-security", "warning", "no security requirement at document or operation level")

    for path, item in paths.items():
        # Kubernetes liveness/readiness probes are intentionally stable and
        # unversioned; business APIs must still live under /vN/.
        if not VERSION_RE.match(path) and path not in PROBE_PATHS:
            add(f"#/paths/{path}", "versioned-path", "error", "path is not versioned (/vN/...)")
        path_params = item.get("parameters", []) if isinstance(item, dict) else []
        for method, operation in item.items():
            if method.lower() not in METHODS or not isinstance(operation, dict):
                continue
            pointer = f"#/paths/{path}/{method}"
            op_id = operation.get("operationId")
            if not op_id:
                add(pointer, "operation-id", "error", "missing operationId")
            if not (operation.get("summary") or operation.get("description")):
                add(pointer, "operation-summary", "warning", "missing summary/description")

            responses = operation.get("responses", {})
            success = [code for code in responses if str(code).startswith("2")]
            if not success:
                add(pointer, "success-response", "error", "no 2xx response documented")
            secured = operation.get("security", global_security)
            if secured:
                for code in ("401", "403", "429"):
                    if code not in responses:
                        add(pointer, "error-response", "warning", f"secured operation lacks documented {code}")

            params = list(path_params) + list(operation.get("parameters", []))
            for param in params:
                if "$ref" in param:
                    param = resolve_ref(spec, param["$ref"])
                if param.get("in") == "path" and not param.get("required"):
                    add(pointer, "path-param-required", "error", f"path parameter {param.get('name')} is not required")

            if method.lower() in {"post", "put", "patch"}:
                body = operation.get("requestBody")
                # POST is also used for bodyless actions (202 Accepted). Require
                # a body only for resource creation (201) or PUT/PATCH.
                creation_post = method.lower() == "post" and "201" in {str(c) for c in success}
                if not body and (method.lower() != "post" or creation_post):
                    add(pointer, "request-body", "warning", "write operation has no requestBody")
                elif body:
                    if "$ref" in body:
                        body = resolve_ref(spec, body["$ref"])
                    for media in body.get("content", {}):
                        if media in {"*/*", "application/*"}:
                            add(pointer, "wildcard-media", "error", f"wildcard request media type {media}")
                if creation_post:
                    header_names = {p.get("name", "").lower() for p in params if p.get("in") == "header"}
                    if "idempotency-key" not in header_names:
                        add(pointer, "idempotency-header", "warning", "POST does not document Idempotency-Key")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--spec", required=True, help="path or http(s) URL to an OpenAPI JSON/YAML document")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-on", choices=["error", "warning", "none"], default="error")
    args = parser.parse_args(argv)

    try:
        spec = load_spec(args.spec)
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"cannot load spec: {exc}", file=sys.stderr)
        return 2
    findings = lint(spec)
    if args.json:
        print(json.dumps({"spec": args.spec, "findings": findings}, indent=2))
    else:
        print(f"spec: {args.spec}; {len(findings)} finding(s)")
        for f in findings:
            print(f"{f['severity'].upper()} {f['pointer']} [{f['rule']}] {f['message']}")
    if args.fail_on == "none":
        return 0
    threshold = {"warning": {"warning", "error"}, "error": {"error"}}[args.fail_on]
    return 1 if any(f["severity"] in threshold for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
