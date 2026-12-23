"""X-09 kmp-shared-core-designer: happy path + negative control + help (offline)."""
import json, pathlib, subprocess, sys
PKG = pathlib.Path(__file__).resolve().parents[3]
RUN = PKG/"skills/cross-platform/kmp-shared-core-designer/scripts/run.py"
HAPPY = {'layers': {'domain': ['Job'], 'data': ['JobRepository'], 'di': 'koin'}, 'expect_actual': [{'declaration': 'Clock', 'android': 'AndroidClock', 'ios': 'IosClock'}]}
BROKEN = {'layers': {'domain': [], 'data': []}, 'expect_actual': [{'declaration': 'Clock', 'android': 'AndroidClock'}]}
EXTRA = []

def run(data, tmp, extra=None):
    inp = tmp/"in.json"; inp.write_text(json.dumps(data))
    out = tmp/"out"
    r = subprocess.run([sys.executable, str(RUN), str(inp), "--output-dir", str(out)] + (extra if extra is not None else EXTRA),
                       capture_output=True, text=True)
    rep = json.loads((out/"report.json").read_text()) if (out/"report.json").exists() else {}
    return r, rep, out

def test_kmp_shared_core_designer_happy(tmp_path):
    r, rep, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, rep)
    assert rep.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_kmp_shared_core_designer_negative(tmp_path):
    r, rep, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, rep)
    assert rep.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_kmp_shared_core_designer_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
