"""Tests for skill D-03 contract-test-runner (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
HAPPY = {"contract": {"operations": [{"id": "createOrder", "method": "POST", "path": "/orders", "auth": "oauth2", "idempotent": True}]}, "consumer_fixtures": [{"name": "android-create", "operation_id": "createOrder", "sent_headers": ["Authorization", "Idempotency-Key"], "authenticated": True}]}
BROKEN = {"contract": {"operations": [{"id": "createOrder", "method": "POST", "path": "/orders", "auth": "oauth2", "idempotent": True}]}, "consumer_fixtures": [{"name": "android-create", "operation_id": "createOrder", "sent_headers": ["Authorization"], "authenticated": True}]}

RUN = PKG / "skills" / "testing" / "contract-test-runner" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_contract_test_runner_happy(tmp_path):
    r, report, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_contract_test_runner_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_contract_test_runner_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
