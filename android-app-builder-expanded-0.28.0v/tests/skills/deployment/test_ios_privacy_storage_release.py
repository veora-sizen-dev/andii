"""X-06 ios-privacy-storage-release: happy path + negative control + help (offline)."""
import json, pathlib, subprocess, sys
PKG = pathlib.Path(__file__).resolve().parents[3]
RUN = PKG/"skills/deployment/ios-privacy-storage-release/scripts/run.py"
HAPPY = {'privacy': {'manifest_present': True, 'required_reason_apis': ['UserDefaults'], 'api_reasons_declared': True}, 'keychain': [{'item': 'refresh_token', 'protection_class': 'whenUnlockedThisDeviceOnly'}], 'testflight': {'build_uploaded': True, 'whats_new': True, 'review_notes': True}}
BROKEN = {'privacy': {'manifest_present': False, 'required_reason_apis': [], 'api_reasons_declared': False}, 'keychain': [{'item': 'refresh_token', 'protection_class': 'default'}], 'testflight': {}}
EXTRA = []

def run(data, tmp, extra=None):
    inp = tmp/"in.json"; inp.write_text(json.dumps(data))
    out = tmp/"out"
    r = subprocess.run([sys.executable, str(RUN), str(inp), "--output-dir", str(out)] + (extra if extra is not None else EXTRA),
                       capture_output=True, text=True)
    rep = json.loads((out/"report.json").read_text()) if (out/"report.json").exists() else {}
    return r, rep, out

def test_ios_privacy_storage_release_happy(tmp_path):
    r, rep, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, rep)
    assert rep.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_ios_privacy_storage_release_negative(tmp_path):
    r, rep, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, rep)
    assert rep.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_ios_privacy_storage_release_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
