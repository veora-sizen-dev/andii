"""Tests for skill D-05 snapshot-visual-regression (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
HAPPY = {"_placeholder": True}
BROKEN = {"shots": [{"name": "login", "platform": "android", "baseline": "/nonexistent/base.png", "actual": "/nonexistent/act.png"}]}

RUN = PKG / "skills" / "testing" / "snapshot-visual-regression" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_snapshot_visual_regression_happy(tmp_path):
    r, report, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_snapshot_visual_regression_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_snapshot_visual_regression_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()

def test_snapshot_with_files(tmp_path):
    base = tmp_path / "base.png"; base.write_bytes(b"PNG-BASE")
    act = tmp_path / "act.png"; act.write_bytes(b"PNG-BASE")
    inp = {"shots": [{"name": "login", "platform": "android", "baseline": str(base), "actual": str(act)}]}
    r, report, _ = run(inp, tmp_path)
    assert r.returncode == 0 and report.get("verdict") == "READY", report
