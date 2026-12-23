"""Tests for skill H-02 deep-link-universal-link (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
HAPPY = {"android_package": "com.example.app", "ios_team_id": "TEAMID", "ios_bundle_id": "com.example.app", "routes": [{"name": "order", "pattern": "/orders/*", "domain": "https://example.com"}]}
BROKEN = {"routes": [{"name": "a", "pattern": "/x", "domain": "http://example.com"}, {"name": "b", "pattern": "/x", "domain": "https://example.com"}]}

RUN = PKG / "skills" / "cross-platform" / "deep-link-universal-link" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_deep_link_universal_link_happy(tmp_path):
    r, report, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_deep_link_universal_link_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_deep_link_universal_link_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
