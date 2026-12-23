"""X-13 saas-privacy-gdpr-180707: happy path + negative control + help (offline)."""
import json, pathlib, subprocess, sys
PKG = pathlib.Path(__file__).resolve().parents[3]
RUN = PKG/"skills/security/saas-privacy-gdpr-180707/scripts/run.py"
HAPPY = {'inventory': [{'data': 'email', 'base': 'contract', 'purpose': 'account', 'retention_days': 365}], 'dsar': {'export': True, 'erase': True}, 'breach': {'process_72h': True}, 'law1807': {'registration_notes': True, 'transfer_basis': 'SCCs'}}
BROKEN = {'inventory': [], 'dsar': {'export': False, 'erase': False}, 'breach': {'process_72h': False}, 'law1807': {}}
EXTRA = []

def run(data, tmp, extra=None):
    inp = tmp/"in.json"; inp.write_text(json.dumps(data))
    out = tmp/"out"
    r = subprocess.run([sys.executable, str(RUN), str(inp), "--output-dir", str(out)] + (extra if extra is not None else EXTRA),
                       capture_output=True, text=True)
    rep = json.loads((out/"report.json").read_text()) if (out/"report.json").exists() else {}
    return r, rep, out

def test_saas_privacy_gdpr_180707_happy(tmp_path):
    r, rep, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, rep)
    assert rep.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_saas_privacy_gdpr_180707_negative(tmp_path):
    r, rep, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, rep)
    assert rep.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_saas_privacy_gdpr_180707_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
