"""X-03 android-release-performance: happy path + negative control + help (offline)."""
import json, pathlib, subprocess, sys
PKG = pathlib.Path(__file__).resolve().parents[3]
RUN = PKG/"skills/build/android-release-performance/scripts/run.py"
HAPPY = {'app': {'min_sdk': 24, 'target_sdk': 36}, 'r8': {'enabled': True, 'keep_rules': ['-keep class com.example.Jobs']}, 'baseline': {'generate': True, 'profile_targets': ['JobsList']}, 'budgets': {'startup_ms': 2000, 'max_aab_mb': 50}}
BROKEN = {'app': {'min_sdk': 21, 'target_sdk': 30}, 'r8': {'enabled': False, 'keep_rules': []}, 'baseline': {'generate': False, 'profile_targets': []}, 'budgets': {}}
EXTRA = []

def run(data, tmp, extra=None):
    inp = tmp/"in.json"; inp.write_text(json.dumps(data))
    out = tmp/"out"
    r = subprocess.run([sys.executable, str(RUN), str(inp), "--output-dir", str(out)] + (extra if extra is not None else EXTRA),
                       capture_output=True, text=True)
    rep = json.loads((out/"report.json").read_text()) if (out/"report.json").exists() else {}
    return r, rep, out

def test_android_release_performance_happy(tmp_path):
    r, rep, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, rep)
    assert rep.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_android_release_performance_negative(tmp_path):
    r, rep, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, rep)
    assert rep.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_android_release_performance_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
