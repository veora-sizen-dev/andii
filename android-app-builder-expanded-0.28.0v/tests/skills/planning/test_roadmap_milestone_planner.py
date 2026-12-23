"""Tests for skill A-03 roadmap-milestone-planner (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
HAPPY = {"milestones": [{"id": "M1", "name": "Contracts", "scope": "api", "exit_tests": ["contract green"], "depends_on": []}, {"id": "M2", "name": "Android MVP", "scope": "app", "exit_tests": ["unit green"], "depends_on": ["M1"]}]}
BROKEN = {"milestones": [{"id": "M1", "exit_tests": [], "depends_on": ["M2"]}, {"id": "M2", "exit_tests": ["t"], "depends_on": ["M1"]}]}

RUN = PKG / "skills" / "planning" / "roadmap-milestone-planner" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_roadmap_milestone_planner_happy(tmp_path):
    r, report, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_roadmap_milestone_planner_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_roadmap_milestone_planner_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
