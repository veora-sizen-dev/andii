#!/usr/bin/env python3
"""Create an idempotent Keycloak reference realm for the Android SaaS backend.

Test credentials only. Never use these values outside a disposable local realm.
Requires a running Keycloak (tested with 26.8.2) and admin credentials.

Environment:
  KC_URL          default http://localhost:8081
  KC_ADMIN        default admin
  KC_ADMIN_PASS   default admin
  KC_REALM        default saas-reference
  KC_API_SECRET   default saas-api-secret
  KC_USER_PASS    default Password123!
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = os.environ.get("KC_URL", "http://localhost:8081").rstrip("/")
ADMIN = os.environ.get("KC_ADMIN", "admin")
ADMIN_PASS = os.environ.get("KC_ADMIN_PASS", "admin")
REALM = os.environ.get("KC_REALM", "saas-reference")
API_SECRET = os.environ.get("KC_API_SECRET", "saas-api-secret")
USER_PASS = os.environ.get("KC_USER_PASS", "Password123!")


def request(method: str, path: str, body=None, token: str | None = None, form: bool = False):
    """Return (status, parsed_body); HTTP errors are returned, not raised."""
    data = None
    headers = {}
    if body is not None:
        if form:
            data = urllib.parse.urlencode(body).encode()
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(BASE + path, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req) as resp:
            raw = resp.read()
            return resp.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        try:
            parsed = json.loads(raw) if raw else None
        except json.JSONDecodeError:
            parsed = raw.decode(errors="replace")
        return exc.code, parsed


def expect(method: str, path: str, body=None, token=None, form: bool = False, allowed=(200, 201, 204)):
    status, parsed = request(method, path, body, token, form)
    if status not in allowed:
        raise RuntimeError(f"{method} {path} -> {status}: {parsed}")
    return status, parsed


def admin_token() -> str:
    _, body = expect(
        "POST",
        "/realms/master/protocol/openid-connect/token",
        {
            "grant_type": "password",
            "client_id": "admin-cli",
            "username": ADMIN,
            "password": ADMIN_PASS,
        },
        form=True,
    )
    return body["access_token"]


def ensure_role(token: str, name: str, description: str) -> None:
    status, _ = request("GET", f"/admin/realms/{REALM}/roles/{name}", token=token)
    if status == 404:
        expect("POST", f"/admin/realms/{REALM}/roles", {"name": name, "description": description}, token)
    elif status != 200:
        raise RuntimeError(f"role lookup {name} -> {status}")


def ensure_client(token: str, payload: dict) -> str:
    _, existing = expect("GET", f"/admin/realms/{REALM}/clients?clientId={payload['clientId']}", token=token)
    if existing:
        client_id = existing[0]["id"]
        expect("PUT", f"/admin/realms/{REALM}/clients/{client_id}", payload, token)
    else:
        expect("POST", f"/admin/realms/{REALM}/clients", payload, token)
        _, existing = expect("GET", f"/admin/realms/{REALM}/clients?clientId={payload['clientId']}", token=token)
        client_id = existing[0]["id"]
    return client_id


def mapper(name: str, kind: str, config: dict) -> dict:
    return {
        "name": name,
        "protocol": "openid-connect",
        "protocolMapper": kind,
        "consentRequired": False,
        "config": config,
    }


def ensure_mappers(token: str, client_id: str, mappers: list[dict]) -> None:
    _, existing = expect("GET", f"/admin/realms/{REALM}/clients/{client_id}/protocol-mappers/models", token=token)
    by_name = {m["name"]: m for m in existing}
    for m in mappers:
        if m["name"] in by_name:
            expect(
                "PUT",
                f"/admin/realms/{REALM}/clients/{client_id}/protocol-mappers/models/{by_name[m['name']]['id']}",
                m,
                token,
            )
        else:
            expect("POST", f"/admin/realms/{REALM}/clients/{client_id}/protocol-mappers/models", m, token)


def role_id(token: str, name: str) -> str:
    _, role = expect("GET", f"/admin/realms/{REALM}/roles/{name}", token=token)
    return role["id"]


def ensure_user(token: str, username: str, email: str, first: str, last: str, tenant: str, roles: list[str]) -> str:
    _, users = expect("GET", f"/admin/realms/{REALM}/users?username={urllib.parse.quote(username)}", token=token)
    payload = {
        "username": username,
        "email": email,
        "firstName": first,
        "lastName": last,
        "enabled": True,
        "emailVerified": True,
        "attributes": {"tenant_id": [tenant]},
        "requiredActions": [],
    }
    if users:
        user_id = users[0]["id"]
        expect("PUT", f"/admin/realms/{REALM}/users/{user_id}", payload, token)
    else:
        expect("POST", f"/admin/realms/{REALM}/users", payload, token)
        _, users = expect("GET", f"/admin/realms/{REALM}/users?username={urllib.parse.quote(username)}", token=token)
        user_id = users[0]["id"]
        expect(
            "PUT",
            f"/admin/realms/{REALM}/users/{user_id}/reset-password",
            {"type": "password", "value": USER_PASS, "temporary": False},
            token,
        )
    _, current_roles = expect("GET", f"/admin/realms/{REALM}/users/{user_id}/role-mappings/realm", token=token)
    have = {r["name"] for r in current_roles}
    missing = [{"id": role_id(token, r), "name": r} for r in roles if r not in have]
    if missing:
        expect("POST", f"/admin/realms/{REALM}/users/{user_id}/role-mappings/realm", missing, token)
    return user_id


def main() -> int:
    token = admin_token()
    status, _ = request("GET", f"/admin/realms/{REALM}", token=token)
    if status == 404:
        expect(
            "POST",
            "/admin/realms",
            {
                "realm": REALM,
                "displayName": "Android SaaS reference",
                "enabled": True,
                "accessTokenLifespan": 300,
                "ssoSessionIdleTimeout": 1800,
                "ssoSessionMaxLifespan": 36000,
                "loginWithEmailAllowed": True,
                "duplicateEmailsAllowed": False,
                "resetPasswordAllowed": True,
                "editUsernameAllowed": False,
                "bruteForceProtected": True,
                "registrationEmailAsUsername": False,
            },
            token,
        )
    elif status != 200:
        raise RuntimeError(f"realm lookup -> {status}")
    _, realm = expect("GET", f"/admin/realms/{REALM}", token=token)
    realm.update(
        {
            "bruteForceProtected": True,
            "accessTokenLifespan": 300,
            "ssoSessionIdleTimeout": 1800,
            "ssoSessionMaxLifespan": 36000,
            "loginWithEmailAllowed": True,
            "duplicateEmailsAllowed": False,
            "resetPasswordAllowed": True,
            "editUsernameAllowed": False,
        }
    )
    expect("PUT", f"/admin/realms/{REALM}", realm, token)
    print(f"realm {REALM} ready")

    # Keycloak 26 hides unmanaged attributes unless the realm policy enables them.
    _, profile = expect("GET", f"/admin/realms/{REALM}/users/profile", token=token)
    profile["unmanagedAttributePolicy"] = "ENABLED"
    expect("PUT", f"/admin/realms/{REALM}/users/profile", profile, token)

    ensure_role(token, "tenant-admin", "Full control inside one tenant")
    ensure_role(token, "member", "Standard tenant member")
    ensure_role(token, "auditor", "Read-only tenant audit access")

    api_id = ensure_client(
        token,
        {
            "clientId": "saas-api",
            "name": "SaaS API (confidential)",
            "protocol": "openid-connect",
            "enabled": True,
            "publicClient": False,
            "secret": API_SECRET,
            "standardFlowEnabled": False,
            "directAccessGrantsEnabled": True,  # test-only convenience; disable in production
            "serviceAccountsEnabled": True,
            "clientAuthenticatorType": "client-secret",
            # Keep assigned realm roles in the access token. A stricter setup can
            # replace this with explicit role scope mappings per client.
            "fullScopeAllowed": True,
            "attributes": {"pkce.code.challenge.method": "S256"},
        },
    )
    ensure_mappers(
        token,
        api_id,
        [
            mapper(
                "audience-saas-api",
                "oidc-audience-mapper",
                {
                    "included.custom.audience": "saas-api",
                    "access.token.claim": "true",
                    "id.token.claim": "false",
                    "introspection.token.claim": "true",
                },
            ),
            mapper(
                "tenant-claim",
                "oidc-usermodel-attribute-mapper",
                {
                    "user.attribute": "tenant_id",
                    "claim.name": "tenant_id",
                    "jsonType.label": "String",
                    "access.token.claim": "true",
                    "id.token.claim": "true",
                    "userinfo.token.claim": "true",
                    "introspection.token.claim": "true",
                },
            ),
            mapper(
                "realm-roles",
                "oidc-usermodel-realm-role-mapper",
                {
                    "claim.name": "realm_access.roles",
                    "jsonType.label": "String",
                    "multivalued": "true",
                    "access.token.claim": "true",
                    "id.token.claim": "false",
                    "userinfo.token.claim": "false",
                    "introspection.token.claim": "true",
                },
            ),
        ],
    )

    ensure_client(
        token,
        {
            "clientId": "android-app",
            "name": "Android app (public, PKCE)",
            "protocol": "openid-connect",
            "enabled": True,
            "publicClient": True,
            "standardFlowEnabled": True,
            "directAccessGrantsEnabled": False,
            "serviceAccountsEnabled": False,
            "fullScopeAllowed": False,
            "redirectUris": ["app://callback", "http://localhost:8080/callback"],
            "webOrigins": ["+", "http://localhost:8080"],
            "attributes": {"pkce.code.challenge.method": "S256"},
        },
    )

    ensure_user(token, "user-1", "user-1@example.com", "User", "One", "tenant-a", ["member"])
    ensure_user(token, "user-3", "user-3@example.com", "User", "Three", "tenant-b", ["member"])
    ensure_user(token, "admin-1", "admin-1@example.com", "Admin", "One", "tenant-a", ["tenant-admin"])

    _, service = expect("GET", f"/admin/realms/{REALM}/clients/{api_id}/service-account-user", token=token)
    expect(
        "PUT",
        f"/admin/realms/{REALM}/users/{service['id']}",
        {**service, "attributes": {"tenant_id": ["tenant-a"]}, "requiredActions": []},
        token,
    )
    _, service_roles = expect("GET", f"/admin/realms/{REALM}/users/{service['id']}/role-mappings/realm", token=token)
    if "tenant-admin" not in {r["name"] for r in service_roles}:
        expect(
            "POST",
            f"/admin/realms/{REALM}/users/{service['id']}/role-mappings/realm",
            [{"id": role_id(token, "tenant-admin"), "name": "tenant-admin"}],
            token,
        )

    print("clients: saas-api (confidential/service account), android-app (public/PKCE S256)")
    print("roles: tenant-admin, member, auditor")
    print("users: user-1 (tenant-a/member), user-3 (tenant-b/member), admin-1 (tenant-a/tenant-admin)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
