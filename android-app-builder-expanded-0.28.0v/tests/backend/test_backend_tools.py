"""Unit/integration tests for the backend pack tooling.

These tests do not need Keycloak/Postgres/Nest running; the runtime checks are
separate evidence scripts. They exercise the Python tools with temporary fixtures.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts/backend"


def run(script: str, *args: str, cwd: Path | None = None):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        cwd=cwd or ROOT, capture_output=True, text=True, timeout=120,
    )


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_inspect_repository_on_temp_tree(tmp_path):
    repo = tmp_path / "repo"
    write(repo / "README.md", "# Demo\n")
    write(repo / "LICENSE", "The MIT License\nPermission is hereby granted, free of charge.\n")
    write(repo / "package.json", json.dumps({"name": "demo", "version": "1.2.3", "license": "MIT", "dependencies": {"x": "1"}}))
    write(repo / "src/index.ts", "export const x = 1;\n")
    write(repo / "test/index.spec.ts", "it('works', () => {});\n")
    out = tmp_path / "report.json"
    result = run("inspect_repository.py", "--repo", str(repo), "--json-out", str(out))
    assert result.returncode == 0, result.stderr
    report = json.loads(out.read_text())
    assert report["license"]["kind"] == "MIT"
    assert report["manifests"]["package.json"]["name"] == "demo"
    assert report["files"]["byLanguage"]["TypeScript"] >= 2


def _git_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=repo, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=repo, check=True)
    write(repo / "LICENSE", "The MIT License\nPermission is hereby granted, free of charge.\n")
    write(repo / "src/main.ts", "export const ok = true;\n")
    subprocess.run(["git", "add", "."], cwd=repo, check=True)
    subprocess.run(["git", "commit", "-qm", "init"], cwd=repo, check=True)
    return repo


def test_verify_repository_evidence_manifest(tmp_path):
    repo = _git_repo(tmp_path)
    commit = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    manifest = write(
        tmp_path / "evidence.json",
        json.dumps({"repositories": [{
            "name": "repo",
            "commit": commit,
            "licenseFile": "LICENSE",
            "licenseNeedle": "MIT License",
            "evidencePaths": ["src/main.ts"],
        }]}),
    )
    out = tmp_path / "result.json"
    result = run("verify_repository_evidence.py", "--manifest", str(manifest), "--repos-root", str(tmp_path), "--json-out", str(out))
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(out.read_text())
    assert report["summary"]["failed"] == 0
    assert report["results"][0]["ok"] is True


def test_selection_advisor_relational_and_sso():
    result = run(
        "selection_advisor.py", "--relational", "5", "--sql-skills", "5",
        "--custom-workflows", "4", "--sso", "4", "--time-to-market", "2", "--json",
    )
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["recommendation"]["option"] in {"supabase", "nestjs_keycloak", "nestjs"}
    assert data["recommendation"]["score"] >= 0


def test_selection_advisor_rejects_bad_range():
    result = run("selection_advisor.py", "--relational", "9", "--json")
    assert result.returncode != 0


def test_policy_lint_good_fixture(tmp_path):
    write(
        tmp_path / "good.controller.ts",
        """
import { Controller, Get } from '@nestjs/common';
import { RequirePermission } from './policy.js';
@Controller('orders')
export class OrdersController {
  @Get()
  @RequirePermission('orders:read')
  list() { return []; }
}
""",
    )
    result = run("policy_lint.py", "--root", str(tmp_path), "--fail-on", "error")
    assert result.returncode == 0, result.stdout


def test_policy_lint_bad_fixture(tmp_path):
    write(
        tmp_path / "bad.controller.ts",
        """
import { Controller, Get, Post } from '@nestjs/common';
import jwt from 'jsonwebtoken';
@Controller('admin')
export class BadController {
  @Get()
  list(req: any) { return req.header('x-tenant-id'); }
  @Post()
  create() { const claims = jwt.decode('token'); return claims; }
}
""",
    )
    result = run("policy_lint.py", "--root", str(tmp_path), "--json", "--fail-on", "error")
    assert result.returncode == 1
    rules = {f["rule"] for f in json.loads(result.stdout)["findings"]}
    assert "route-without-policy" in rules
    assert "tenant-header-unchecked" in rules
    assert "jwt-decode" in rules


def test_openapi_lint_good_and_bad(tmp_path):
    good = {
        "openapi": "3.0.0",
        "info": {"title": "Demo", "version": "1"},
        "components": {"securitySchemes": {"bearer": {"type": "http", "scheme": "bearer"}}},
        "security": [{"bearer": []}],
        "paths": {
            "/v1/orders": {
                "get": {
                    "operationId": "listOrders",
                    "summary": "List orders",
                    "responses": {
                        "200": {"description": "ok"},
                        "401": {"description": "unauthorized"},
                        "403": {"description": "forbidden"},
                        "429": {"description": "rate limited"},
                    },
                }
            }
        },
    }
    spec = write(tmp_path / "openapi.json", json.dumps(good))
    result = run("openapi_lint.py", "--spec", str(spec), "--fail-on", "error")
    assert result.returncode == 0, result.stdout

    bad = {"openapi": "3.0.0", "info": {"title": "Bad", "version": "1"}, "paths": {"/orders": {"get": {"responses": {}}}}}
    bad_spec = write(tmp_path / "bad.json", json.dumps(bad))
    result = run("openapi_lint.py", "--spec", str(bad_spec), "--json", "--fail-on", "error")
    assert result.returncode == 1
    rules = {f["rule"] for f in json.loads(result.stdout)["findings"]}
    assert "versioned-path" in rules
    assert "operation-id" in rules
    assert "success-response" in rules
    assert "security-schemes" in rules


def _rsa_jwks(tmp_path: Path):
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    private_pem = key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()
    )
    jwk = json.loads(jwt.algorithms.RSAAlgorithm.to_jwk(key.public_key()))
    jwk.update({"kid": "test-key", "use": "sig", "alg": "RS256"})
    jwks = write(tmp_path / "jwks.json", json.dumps({"keys": [jwk]}))
    return private_pem, jwks


def test_jwt_conformance_accepts_valid_token(tmp_path):
    private_pem, jwks = _rsa_jwks(tmp_path)
    token = jwt.encode(
        {
            "iss": "https://id.example.com/realms/test",
            "aud": "saas-api",
            "sub": "user-1",
            "tenant_id": "tenant-a",
            "exp": 4102444800,
            "iat": 1700000000,
        },
        private_pem,
        algorithm="RS256",
        headers={"kid": "test-key"},
    )
    result = run(
        "jwt_conformance.py", "--token", token, "--jwks", str(jwks),
        "--issuer", "https://id.example.com/realms/test", "--audience", "saas-api", "--tenant", "tenant-a",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PASS signature-and-standard-claims" in result.stdout


def test_jwt_conformance_rejects_wrong_audience(tmp_path):
    private_pem, jwks = _rsa_jwks(tmp_path)
    token = jwt.encode(
        {
            "iss": "https://id.example.com/realms/test",
            "aud": "other-api",
            "sub": "user-1",
            "tenant_id": "tenant-a",
            "exp": 4102444800,
        },
        private_pem,
        algorithm="RS256",
        headers={"kid": "test-key"},
    )
    result = run(
        "jwt_conformance.py", "--token", token, "--jwks", str(jwks),
        "--issuer", "https://id.example.com/realms/test", "--audience", "saas-api",
    )
    assert result.returncode == 1


def test_scaffold_backend_feature(tmp_path):
    target = tmp_path / "invoices"
    result = run(
        "scaffold_backend_feature.py", "--name", "Invoice", "--route", "invoices",
        "--permission", "invoices:read", "--target", str(target),
    )
    assert result.returncode == 0, result.stdout + result.stderr
    files = sorted(p.name for p in target.iterdir())
    assert files == ["invoice.controller.ts", "invoice.module.ts", "invoice.service.spec.ts", "invoice.service.ts", "invoice.types.ts"]
    combined = "\n".join(p.read_text() for p in target.iterdir())
    assert "__Name__" not in combined and "__name__" not in combined
    assert "@RequirePermission('invoices:read')" in combined
    assert "principal.tenantId" in combined


def test_scaffold_refuses_overwrite(tmp_path):
    target = tmp_path / "invoices"
    target.mkdir()
    write(target / "invoice.module.ts", "// existing\n")
    result = run(
        "scaffold_backend_feature.py", "--name", "Invoice", "--route", "invoices",
        "--permission", "invoices:read", "--target", str(target),
    )
    assert result.returncode != 0
    assert (target / "invoice.module.ts").read_text() == "// existing\n"


def test_backend_pack_validator():
    result = run("validate_backend_pack.py", "--skill", str(ROOT), "--strict")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "OK: backend pack is internally consistent." in result.stdout
