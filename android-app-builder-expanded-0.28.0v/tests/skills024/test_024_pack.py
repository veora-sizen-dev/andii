"""Tests for 0.24.0 additions: frameworks, integration, languages (offline)."""
import json, pathlib, subprocess, sys
PKG = pathlib.Path(__file__).resolve().parents[2]

def test_validator_ready():
    r = subprocess.run([sys.executable, str(PKG/"scripts/skills/validate_024_pack.py"), "--root", str(PKG)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert '"verdict": "READY"' in r.stdout

def test_framework_modules_complete():
    for md in (PKG/"references/frameworks").glob("*.md"):
        if md.name == "README.md": continue
        t = md.read_text()
        for sec in ["## When to choose", "## Architecture pattern", "## Store release"]:
            assert sec in t, (md.name, sec)

def test_compatibility_matrix_rows():
    d = json.loads((PKG/"references/integration/compatibility-matrix.json").read_text())
    assert len(d["rows"]) >= 9
    assert all(r.get("framework") and r.get("language") for r in d["rows"])

def test_language_packs_structure():
    for lang in ["swift","kotlin","dart","typescript","objective-c","csharp"]:
        base = PKG/"languages"/lang
        assert (base/"versions.json").exists()
        assert (base/"scripts/verify-env.py").exists()
        assert list((base/"samples").glob("probe.*")), lang
        assert "macOS" in (base/"README.md").read_text() or lang in ("kotlin",)

def test_typescript_probe_runs():
    probe = PKG/"languages/typescript/samples/probe.ts"
    r = subprocess.run(["node", "--experimental-strip-types", str(probe)], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.strip().endswith("42"), r.stdout + r.stderr

def test_verify_env_honest_failure_or_pass():
    # TypeScript: node/npm/tsc are present in this sandbox -> must PASS with exit 0 and OK rows.
    r = subprocess.run([sys.executable, str(PKG/"languages/typescript/scripts/verify-env.py")],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "verify-env [TypeScript / JavaScript]: PASS" in r.stdout
    assert "'status': 'OK'" in r.stdout and "MISSING" not in r.stdout and "ERROR" not in r.stdout
    assert "42" in r.stdout  # probe expectation documented
    # Swift: no swift/swiftlint/swiftformat on PATH in this Linux sandbox -> honest FAIL, exit 1.
    # If a future sandbox installs them, PASS+exit0 is equally acceptable; anything else is a bug.
    r2 = subprocess.run([sys.executable, str(PKG/"languages/swift/scripts/verify-env.py")],
                        capture_output=True, text=True)
    assert "42" in r2.stdout
    if r2.returncode == 0:
        assert "verify-env [Swift]: PASS" in r2.stdout
    else:
        assert r2.returncode == 1
        assert "FAIL" in r2.stdout and "MISSING" in r2.stdout
