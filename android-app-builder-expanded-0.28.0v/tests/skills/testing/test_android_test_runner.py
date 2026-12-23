"""Tests for skill D-01 android-test-runner (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
HAPPY = {"tasks": [":app:testDebugUnitTest"]}
BROKEN = {"tasks": [":app:testDebugUnitTest"]}

RUN = PKG / "skills" / "testing" / "android-test-runner" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_android_test_runner_happy(tmp_path):
    r, report, out = run(HAPPY, tmp_path, "--dry-run")
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_android_test_runner_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") == "BLOCKED"  # live preflight: toolchain absent in sandbox => unverified-live, never a pass

def test_android_test_runner_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()

def test_dryrun_plan(tmp_path):
    r, report, out = run(HAPPY, tmp_path, "--dry-run")
    assert r.returncode == 0 and report.get("verdict") == "READY"
    assert report.get("dry_run") is True
