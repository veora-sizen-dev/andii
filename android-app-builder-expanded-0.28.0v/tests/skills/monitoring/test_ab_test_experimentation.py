"""Tests for skill G-05 ab-test-experimentation (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
HAPPY = {"hypothesis": "one-tap reorder lifts orders", "primary_metric": "order_rate", "guardrails": ["crash_free"], "variants": ["A", "B"], "taxonomy_events": [{"name": "order_rate"}, {"name": "crash_free"}]}
BROKEN = {"primary_metric": "nope_metric", "guardrails": [], "variants": ["A"], "taxonomy_events": [{"name": "order_rate"}]}

RUN = PKG / "skills" / "monitoring" / "ab-test-experimentation" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_ab_test_experimentation_happy(tmp_path):
    r, report, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_ab_test_experimentation_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_ab_test_experimentation_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
