"""Offline tests for the distinct backend workflow generator."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/backend/backend_workflow.py"


def run(*args: str):
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=ROOT, capture_output=True, text=True, timeout=30)


def write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def test_detects_existing_adapters(tmp_path):
    write(tmp_path / "appwrite.json", '{"endpoint":"APPWRITE_ENDPOINT"}')
    result = run("detect", "--root", str(tmp_path))
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert "appwrite" in data["detected"]
    assert data["conflict"] is False


def test_selection_keeps_identity_and_baas_distinct(tmp_path):
    req = write(tmp_path / "requirements.json", json.dumps({"relational_depth": 5, "sql_skills": 5, "enterprise_sso": 4, "mfa": 4, "custom_workflows": 4}))
    result = run("select", "--requirements", str(req))
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["recommendation"]["adapter"] in {"nestjs", "keycloak", "supabase"}
    assert len(data["ranked"]) == 4


def test_generates_and_validates_supabase_bundle(tmp_path):
    req = write(tmp_path / "requirements.json", "{}")
    target = tmp_path / "generated"
    result = run("generate", "--adapter", "supabase", "--name", "Threadline", "--requirements", str(req), "--target", str(target))
    assert result.returncode == 0, result.stderr
    assert (target / "backend-manifest.json").is_file()
    assert "SUPABASE_SERVICE_ROLE_KEY" in (target / ".env.example").read_text()
    check = run("validate", "--bundle", str(target))
    assert check.returncode == 0, check.stdout + check.stderr
    assert json.loads(check.stdout)["status"] == "valid"


def test_keycloak_bundle_requires_pkce_and_refuses_overwrite(tmp_path):
    req = write(tmp_path / "requirements.json", "{}")
    target = tmp_path / "generated"
    assert run("generate", "--adapter", "keycloak", "--name", "Identity", "--requirements", str(req), "--target", str(target)).returncode == 0
    assert "S256" in (target / "android-integration.md").read_text()
    blocked = run("generate", "--adapter", "keycloak", "--name", "Identity", "--requirements", str(req), "--target", str(target))
    assert blocked.returncode != 0


def test_detects_conflicting_adapters(tmp_path):
    write(tmp_path / "appwrite.env", "APPWRITE_PROJECT_ID=x")
    write(tmp_path / "supabase.env", "SUPABASE_URL=x")
    data = json.loads(run("detect", "--root", str(tmp_path)).stdout)
    assert data["conflict"] is True
    assert set(data["detected"]) == {"appwrite", "supabase"}
