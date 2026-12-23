#!/usr/bin/env python3
"""Export a sanitized, reviewable snapshot of the reference realm.

The snapshot contains realm settings, clients, protocol mappers, roles and
groups. Users are exported separately without credentials. Client secrets are
replaced with CHANGE_ME; setup_realm.py is the reproducible source of truth.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = os.environ.get("KC_URL", "http://localhost:8081").rstrip("/")
REALM = os.environ.get("KC_REALM", "saas-reference")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))


def get(path: str, token: str):
    req = urllib.request.Request(BASE + path, headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def admin_token() -> str:
    data = urllib.parse.urlencode(
        {"grant_type": "password", "client_id": "admin-cli", "username": "admin", "password": "admin"}
    ).encode()
    req = urllib.request.Request(
        BASE + "/realms/master/protocol/openid-connect/token",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["access_token"]


def main() -> int:
    token = admin_token()
    realm = get(f"/admin/realms/{REALM}", token)
    clients = get(f"/admin/realms/{REALM}/clients", token)
    for client in clients:
        client["protocolMappers"] = get(f"/admin/realms/{REALM}/clients/{client['id']}/protocol-mappers/models", token)
        if client.get("secret"):
            client["secret"] = "CHANGE_ME"
    roles = get(f"/admin/realms/{REALM}/roles", token)
    groups = get(f"/admin/realms/{REALM}/groups", token)
    snapshot = {
        "_note": "Sanitized snapshot. Use setup_realm.py to provision; secrets are not exported.",
        "realm": realm,
        "clients": clients,
        "roles": {"realm": roles},
        "groups": groups,
    }
    with open(os.path.join(OUT_DIR, "realm-export.json"), "w", encoding="utf-8") as fh:
        json.dump(snapshot, fh, indent=2)
        fh.write("\n")

    users = get(f"/admin/realms/{REALM}/users?max=100", token)
    user_snapshot = []
    for user in users:
        user_roles = get(f"/admin/realms/{REALM}/users/{user['id']}/role-mappings/realm", token)
        user_snapshot.append(
            {
                "username": user["username"],
                "email": user.get("email"),
                "enabled": user.get("enabled"),
                "emailVerified": user.get("emailVerified"),
                "attributes": user.get("attributes", {}),
                "realmRoles": sorted(r["name"] for r in user_roles),
            }
        )
    with open(os.path.join(OUT_DIR, "users-export.json"), "w", encoding="utf-8") as fh:
        json.dump(
            {
                "realm": REALM,
                "generatedAt": datetime.now(timezone.utc).isoformat(),
                "note": "No credentials are exported. Passwords are set by setup_realm.py.",
                "users": user_snapshot,
            },
            fh,
            indent=2,
        )
        fh.write("\n")
    print(f"realm-export.json: {len(clients)} clients, {len(roles)} realm roles, {len(groups)} groups")
    print(f"users-export.json: {len(user_snapshot)} users")
    return 0


if __name__ == "__main__":
    sys.exit(main())
