"""Tests for skill C-04 artifact-packager (offline; happy path + negative control + dry-run where applicable)."""
import json, pathlib, subprocess, sys

PKG = pathlib.Path(__file__).resolve().parents[3]
# Fixture note (0.28.0v): the happy path needs real artifact/SBOM files per the
# C-04 contract, so HAPPY is built inside the test from tmp_path files.
# The previous {"_placeholder": True} fixtures could never reach READY.
HAPPY = None
BROKEN = {"_placeholder": True}

RUN = PKG / "skills" / "build" / "artifact-packager" / "scripts" / "run.py"

def run(inp, tmp_path, *extra):
    f = tmp_path / "input.json"; f.write_text(json.dumps(inp))
    out = tmp_path / "out"
    r = subprocess.run([sys.executable, str(RUN), str(f), "--output-dir", str(out), *extra],
                       capture_output=True, text=True)
    report = json.loads((out / "report.json").read_text()) if (out / "report.json").exists() else {}
    return r, report, out

def test_artifact_packager_happy(tmp_path):
    art = tmp_path / "app-release.aab"; art.write_bytes(b"fake-aab-bytes")
    sbom = tmp_path / "sbom.json"; sbom.write_text('{"components": []}')
    inp = {"artifacts": [{"platform": "android", "kind": "aab", "path": str(art)}], "sbom_path": str(sbom)}
    r, report, out = run(inp, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, report)
    assert report.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_artifact_packager_negative(tmp_path):
    r, report, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, report)
    assert report.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_artifact_packager_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()

def test_packager_with_real_files(tmp_path):
    art = tmp_path / "app-release.aab"; art.write_bytes(b"fake-aab-bytes")
    sbom = tmp_path / "sbom.json"; sbom.write_text('{"components": []}')
    inp = {"artifacts": [{"platform": "android", "kind": "aab", "path": str(art)}], "sbom_path": str(sbom)}
    r, report, out = run(inp, tmp_path)
    assert r.returncode == 0 and report.get("verdict") == "READY", report
    assert (out / "bundle" / "checksums.sha256").exists()

def test_packager_missing_artifact(tmp_path):
    inp = {"artifacts": [{"platform": "android", "kind": "aab", "path": "/nonexistent/x.aab"}], "sbom_path": "/nonexistent/sbom.json"}
    r, report, _ = run(inp, tmp_path)
    assert r.returncode == 1 and report.get("verdict") == "BLOCKED"
