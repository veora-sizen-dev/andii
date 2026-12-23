"""Tests for skill A-02 platform-strategy-decider (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
HAPPY = {"features": [{"name": "reports", "options": {"kmp-shared": 8, "native-both": 6}}, {"name": "camera", "native_required": True, "options": {"native-both": 9, "kmp-shared": 4}}]}
BROKEN = {"features": [{"name": "x", "options": {"only": 1}}]}

RUN = PKG / "skills" / "planning" / "platform-strategy-decider" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_platform_strategy_decider_happy(tmp_path):
    r, report, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_platform_strategy_decider_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_platform_strategy_decider_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
