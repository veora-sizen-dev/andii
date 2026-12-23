#!/usr/bin/env python3
"""Verify a JWT against a JWKS endpoint/file and assert the claims this pack requires.

This is a resource-server conformance check, not an authorization test. It validates
signature, algorithm, issuer, audience, expiry and the tenant claim type.

Usage:
    python3 jwt_conformance.py --token "$TOKEN" \
      --jwks http://localhost:8081/realms/saas-reference/protocol/openid-connect/certs \
      --issuer http://localhost:8081/realms/saas-reference --audience saas-api

    python3 jwt_conformance.py --token "$TOKEN" --jwks jwks.json --issuer ... --audience ...

Exit 0 only when every check passes.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

try:
    import jwt
    from jwt import PyJWKClient, PyJWKSet
except ImportError as exc:  # pragma: no cover - environment guard
    raise SystemExit("PyJWT is required: pip install 'pyjwt[crypto]'") from exc


def load_jwks(source: str) -> dict:
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=15) as resp:
            return json.loads(resp.read())
    return json.loads(Path(source).read_text(encoding="utf-8"))


def signing_key(token: str, source: str):
    if source.startswith(("http://", "https://")):
        return PyJWKClient(source).get_signing_key_from_jwt(token).key
    jwks = PyJWKSet.from_dict(load_jwks(source))
    header = jwt.get_unverified_header(token)
    for key in jwks.keys:
        if key.key_id == header.get("kid"):
            return key.key
    raise ValueError(f"no JWKS key for kid={header.get('kid')!r}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--token", required=True)
    parser.add_argument("--jwks", required=True, help="JWKS URL or JSON file")
    parser.add_argument("--issuer", required=True)
    parser.add_argument("--audience", required=True)
    parser.add_argument("--algorithm", default="RS256")
    parser.add_argument("--tenant-claim", default="tenant_id")
    parser.add_argument("--tenant", help="expected tenant value")
    parser.add_argument("--leeway", type=int, default=5)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    checks: list[dict] = []

    def check(name: str, ok: bool, detail):
        checks.append({"check": name, "ok": ok, "detail": detail})

    try:
        header = jwt.get_unverified_header(args.token)
        check("header-algorithm", header.get("alg") == args.algorithm, header.get("alg"))
        key = signing_key(args.token, args.jwks)
        claims = jwt.decode(
            args.token,
            key,
            algorithms=[args.algorithm],
            issuer=args.issuer,
            audience=args.audience,
            leeway=args.leeway,
        )
        check("signature-and-standard-claims", True, "verified")
    except Exception as exc:  # noqa: BLE001 - report the reason
        checks.append({"check": "signature-and-standard-claims", "ok": False, "detail": f"{type(exc).__name__}: {exc}"})
        claims = {}

    tenant = claims.get(args.tenant_claim)
    check("tenant-claim-present", isinstance(tenant, str) and bool(tenant), tenant)
    if args.tenant:
        check("tenant-claim-value", tenant == args.tenant, f"got={tenant!r} expected={args.tenant!r}")
    check("subject-present", isinstance(claims.get("sub"), str) and bool(claims.get("sub")), claims.get("sub"))
    check("audience-list-or-string", isinstance(claims.get("aud"), (list, str)), claims.get("aud"))
    check("expiry-present", isinstance(claims.get("exp"), int), claims.get("exp"))

    failed = [c for c in checks if not c["ok"]]
    report = {"issuer": args.issuer, "audience": args.audience, "summary": {"total": len(checks), "passed": len(checks) - len(failed), "failed": len(failed)}, "checks": checks}
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{len(checks) - len(failed)}/{len(checks)} checks passed")
        for c in checks:
            print(f"{'PASS' if c['ok'] else 'FAIL'} {c['check']}: {c['detail']}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
