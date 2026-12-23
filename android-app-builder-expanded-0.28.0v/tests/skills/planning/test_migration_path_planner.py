"""P-24-04 migration-path-planner: happy path + negative control + help (offline)."""
import json, pathlib, subprocess, sys
PKG = pathlib.Path(__file__).resolve().parents[3]
RUN = PKG/"skills/planning/migration-path-planner/scripts/run.py"
HAPPY = {'from_stack': 'Android Views', 'to_stack': 'Jetpack Compose', 'slices': [{'id': 's1', 'title': 'tokens', 'depends_on': [], 'exit_tests': ['golden pass']}, {'id': 's2', 'title': 'screens', 'depends_on': ['s1'], 'exit_tests': ['maestro pass']}]}
BROKEN = {'from_stack': 'UIKit', 'to_stack': 'SwiftUI', 'slices': [{'id': 's1', 'title': 'a', 'depends_on': ['s2']}, {'id': 's2', 'title': 'b', 'depends_on': ['s1']}]}
EXTRA = []

def run(data, tmp, extra=None):
    inp = tmp/"in.json"; inp.write_text(json.dumps(data))
    out = tmp/"out"
    r = subprocess.run([sys.executable, str(RUN), str(inp), "--output-dir", str(out)] + (extra if extra is not None else EXTRA),
                       capture_output=True, text=True)
    rep = json.loads((out/"report.json").read_text()) if (out/"report.json").exists() else {}
    return r, rep, out

def test_migration_path_planner_happy(tmp_path):
    r, rep, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, rep)
    assert rep.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_migration_path_planner_negative(tmp_path):
    r, rep, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, rep)
    assert rep.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_migration_path_planner_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
