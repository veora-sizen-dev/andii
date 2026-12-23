#!/usr/bin/env python3
"""Runtime conformance checks for Keycloak 26.x + the NestJS reference service.

Writes a machine-readable evidence file and exits non-zero on any failure.
Test-only credentials; do not reuse outside a disposable environment.

Environment:
  KC_URL          default http://localhost:8081
  KC_REALM        default saas-reference
  KC_REPRO_REALM  default saas-reference-repro
  API_URL         default http://localhost:3100
  EVIDENCE_FILE   default runtime-evidence.json
"""

from __future__ import annotations

import base64
import hashlib
import http.client
import json
import os
import secrets
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

import jwt

BASE = os.environ.get("KC_URL", "http://localhost:8081").rstrip("/")
REALM = os.environ.get("KC_REALM", "saas-reference")
REPRO = os.environ.get("KC_REPRO_REALM", "saas-reference-repro")
API = os.environ.get("API_URL", "http://localhost:3100").rstrip("/")
OUT = os.environ.get("EVIDENCE_FILE", os.path.join(os.path.dirname(__file__), "runtime-evidence.json"))
USER_PASS = os.environ.get("KC_USER_PASS", "Password123!")
API_SECRET = os.environ.get("KC_API_SECRET", "saas-api-secret")

results: list[dict] = []


def check(name: str, fn) -> None:
    try:
        detail = fn()
        results.append({"check": name, "status": "pass", "detail": detail})
    except Exception as exc:  # noqa: BLE001 - evidence collection
        results.append({"check": name, "status": "fail", "detail": f"{type(exc).__name__}: {exc}"})


def get_json(url: str, data: dict | None = None, headers: dict | None = None):
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers or {})
    if body:
        req.add_header("Content-Type", "application/x-www-form-urlencoded")
    with urllib.request.urlopen(req) as resp:
        return resp.status, json.loads(resp.read())


def admin_token() -> str:
    _, body = get_json(
        f"{BASE}/realms/master/protocol/openid-connect/token",
        {"grant_type": "password", "client_id": "admin-cli", "username": "admin", "password": "admin"},
    )
    return body["access_token"]


def service_token(realm: str) -> str:
    _, body = get_json(
        f"{BASE}/realms/{realm}/protocol/openid-connect/token",
        {"grant_type": "client_credentials", "client_id": "saas-api", "client_secret": API_SECRET},
    )
    return body["access_token"]


def user_token(realm: str, username: str) -> str:
    _, body = get_json(
        f"{BASE}/realms/{realm}/protocol/openid-connect/token",
        {
            "grant_type": "password",
            "client_id": "saas-api",
            "client_secret": API_SECRET,
            "username": username,
            "password": USER_PASS,
            "scope": "openid",
        },
    )
    return body["access_token"]


def claims(token: str) -> dict:
    payload = token.split(".")[1]
    payload += "=" * (-len(payload) % 4)
    return json.loads(base64.urlsafe_b64decode(payload))


def decode_verified(token: str, realm: str) -> dict:
    issuer = f"{BASE}/realms/{realm}"
    jwks = jwt.PyJWKClient(issuer + "/protocol/openid-connect/certs")
    key = jwks.get_signing_key_from_jwt(token)
    return jwt.decode(token, key.key, algorithms=["RS256"], audience="saas-api", issuer=issuer)


def http_get(url: str, headers: dict | None = None) -> tuple[int, dict, str]:
    parsed = urllib.parse.urlparse(url)
    conn = http.client.HTTPConnection(parsed.hostname, parsed.port or 80, timeout=10)
    path = parsed.path + ("?" + parsed.query if parsed.query else "")
    conn.request("GET", path, headers=headers or {})
    resp = conn.getresponse()
    body = resp.read().decode(errors="replace")
    return resp.status, dict(resp.getheaders()), body


def discovery():
    _, d = get_json(f"{BASE}/realms/{REALM}/.well-known/openid-configuration")
    assert d["issuer"] == f"{BASE}/realms/{REALM}"
    assert "S256" in d["code_challenge_methods_supported"]
    for endpoint in ("authorization_endpoint", "token_endpoint", "jwks_uri", "introspection_endpoint", "revocation_endpoint"):
        assert d.get(endpoint), endpoint
    return {
        "issuer": d["issuer"],
        "pkce": d["code_challenge_methods_supported"],
        "grant_types": d["grant_types_supported"],
        "endpoints": {k: d[k] for k in ("authorization_endpoint", "token_endpoint", "jwks_uri", "introspection_endpoint")},
    }


def client_credentials_verified():
    token = service_token(REALM)
    c = decode_verified(token, REALM)
    assert c["aud"] == ["saas-api", "account"] or "saas-api" in c["aud"]
    assert c["tenant_id"] == "tenant-a"
    assert "tenant-admin" in c["realm_access"]["roles"]
    return {"aud": c["aud"], "tenant_id": c["tenant_id"], "roles": c["realm_access"]["roles"], "sub": c["sub"]}


def user_token_verified():
    token = user_token(REALM, "user-1")
    c = decode_verified(token, REALM)
    assert c["tenant_id"] == "tenant-a"
    assert "member" in c["realm_access"]["roles"]
    assert c["preferred_username"] == "user-1"
    return {"tenant_id": c["tenant_id"], "roles": c["realm_access"]["roles"], "preferred_username": c["preferred_username"]}


def introspection():
    token = service_token(REALM)
    _, body = get_json(
        f"{BASE}/realms/{REALM}/protocol/openid-connect/token/introspect",
        {"token": token, "client_id": "saas-api", "client_secret": API_SECRET},
    )
    assert body["active"] is True
    assert body["tenant_id"] == "tenant-a"
    assert "saas-api" in (body.get("aud") or [])
    return {"active": body["active"], "tenant_id": body["tenant_id"], "aud": body.get("aud"), "scope": body.get("scope")}


def pkce_s256_accepted():
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    query = urllib.parse.urlencode(
        {
            "client_id": "android-app",
            "response_type": "code",
            "redirect_uri": "app://callback",
            "scope": "openid profile",
            "state": secrets.token_urlsafe(16),
            "code_challenge": challenge,
            "code_challenge_method": "S256",
            "prompt": "none",
        }
    )
    status, headers, _ = http_get(f"{BASE}/realms/{REALM}/protocol/openid-connect/auth?{query}")
    location = headers.get("Location", "")
    assert status in (302, 303), status
    assert "error=invalid_request" not in location, location
    assert "error=login_required" in location or "code=" in location, location
    return {"status": status, "redirect": location.split("?")[0], "error": "login_required" if "login_required" in location else "code"}


def pkce_plain_rejected():
    query = urllib.parse.urlencode(
        {
            "client_id": "android-app",
            "response_type": "code",
            "redirect_uri": "app://callback",
            "scope": "openid",
            "state": secrets.token_urlsafe(16),
            "code_challenge": "a" * 43,
            "code_challenge_method": "plain",
            "prompt": "none",
        }
    )
    status, headers, _ = http_get(f"{BASE}/realms/{REALM}/protocol/openid-connect/auth?{query}")
    location = headers.get("Location", "")
    assert status in (302, 303), status
    assert "error=invalid_request" in location, location
    return {"status": status, "error": "invalid_request"}


def public_client_config():
    token = admin_token()
    req = urllib.request.Request(f"{BASE}/admin/realms/{REALM}/clients?clientId=android-app", headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(req) as resp:
        client = json.loads(resp.read())[0]
    assert client["publicClient"] is True
    assert client["attributes"].get("pkce.code.challenge.method") == "S256"
    assert client["directAccessGrantsEnabled"] is False
    return {
        "publicClient": client["publicClient"],
        "pkce": client["attributes"].get("pkce.code.challenge.method"),
        "redirectUris": client["redirectUris"],
        "directAccessGrantsEnabled": client["directAccessGrantsEnabled"],
    }


def realm_isolation_issuer_mismatch():
    token = service_token(REPRO)
    assert claims(token)["iss"].endswith("/realms/" + REPRO)
    status, headers, body = http_get(API + "/v1/orders", {"Authorization": "Bearer " + token, "X-Tenant-Id": "tenant-a"})
    assert status == 401, (status, body)
    return {"status": status, "expected": "401 because the API trusts only " + REALM, "problem": json.loads(body).get("code")}


def nest_accepts_trusted_realm():
    token = service_token(REALM)
    status, headers, body = http_get(API + "/v1/orders", {"Authorization": "Bearer " + token, "X-Tenant-Id": "tenant-a"})
    assert status == 200, (status, body)
    return {"status": status, "rateLimit": headers.get("X-RateLimit-Limit"), "total": json.loads(body).get("total")}


def nest_tenant_mismatch():
    token = service_token(REALM)
    status, _, body = http_get(API + "/v1/orders", {"Authorization": "Bearer " + token, "X-Tenant-Id": "tenant-b"})
    assert status == 403, (status, body)
    return {"status": status, "code": json.loads(body).get("code")}


def admin_requires_auth():
    status, _, _ = http_get(f"{BASE}/admin/realms/{REALM}/users")
    assert status == 401, status
    return {"status": status}


def realm_hardening():
    token = admin_token()
    req = urllib.request.Request(f"{BASE}/admin/realms/{REALM}", headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(req) as resp:
        realm = json.loads(resp.read())
    assert realm.get("bruteForceProtected") is True
    assert realm.get("accessTokenLifespan", 300) <= 900
    return {"bruteForceProtected": realm.get("bruteForceProtected"), "accessTokenLifespan": realm.get("accessTokenLifespan")}


CHECKS = [
    ("discovery", discovery),
    ("client_credentials_signature_and_claims", client_credentials_verified),
    ("user_token_claims", user_token_verified),
    ("token_introspection", introspection),
    ("pkce_s256_accepted", pkce_s256_accepted),
    ("pkce_plain_rejected", pkce_plain_rejected),
    ("android_public_client_config", public_client_config),
    ("realm_isolation_issuer_mismatch", realm_isolation_issuer_mismatch),
    ("nest_accepts_trusted_realm", nest_accepts_trusted_realm),
    ("nest_tenant_mismatch", nest_tenant_mismatch),
    ("admin_api_requires_auth", admin_requires_auth),
    ("realm_hardening", realm_hardening),
]


def main() -> int:
    for name, fn in CHECKS:
        check(name, fn)
    failed = [r for r in results if r["status"] != "pass"]
    evidence = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "keycloak": {"url": BASE, "realm": REALM, "reproRealm": REPRO},
        "api": API,
        "summary": {"total": len(results), "passed": len(results) - len(failed), "failed": len(failed)},
        "checks": results,
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(evidence, fh, indent=2)
        fh.write("\n")
    print(json.dumps(evidence["summary"], indent=2))
    for r in failed:
        print(f"FAIL {r['check']}: {r['detail']}")
    print("evidence:", OUT)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
