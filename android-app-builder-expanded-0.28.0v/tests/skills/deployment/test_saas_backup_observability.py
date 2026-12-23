"""X-14 saas-backup-observability: happy path + negative control + help (offline)."""
import json, pathlib, subprocess, sys
PKG = pathlib.Path(__file__).resolve().parents[3]
RUN = PKG/"skills/deployment/saas-backup-observability/scripts/run.py"
HAPPY = {'backup': {'rpo_hours': 1, 'rto_hours': 4, 'pitr': True, 'restore_drill_days': 30}, 'observability': {'metrics': True, 'logs': True, 'traces': True, 'slo_alerts': ['api-availability']}}
BROKEN = {'backup': {'rpo_hours': 24, 'rto_hours': 1, 'pitr': False, 'restore_drill_days': 0}, 'observability': {}}
EXTRA = []

def run(data, tmp, extra=None):
    inp = tmp/"in.json"; inp.write_text(json.dumps(data))
    out = tmp/"out"
    r = subprocess.run([sys.executable, str(RUN), str(inp), "--output-dir", str(out)] + (extra if extra is not None else EXTRA),
                       capture_output=True, text=True)
    rep = json.loads((out/"report.json").read_text()) if (out/"report.json").exists() else {}
    return r, rep, out

def test_saas_backup_observability_happy(tmp_path):
    r, rep, out = run(HAPPY, tmp_path)
    assert r.returncode == 0, (r.stdout, r.stderr, rep)
    assert rep.get("verdict") == "READY"
    assert out.exists() and any(out.iterdir())

def test_saas_backup_observability_negative(tmp_path):
    r, rep, _ = run(BROKEN, tmp_path)
    assert r.returncode in (1, 2), (r.stdout, rep)
    assert rep.get("verdict") in ("BLOCKED", "NEEDS_WORK")

def test_saas_backup_observability_help():
    r = subprocess.run([sys.executable, str(RUN), "--help"], capture_output=True, text=True)
    assert r.returncode == 0 and "usage" in (r.stdout + r.stderr).lower()
