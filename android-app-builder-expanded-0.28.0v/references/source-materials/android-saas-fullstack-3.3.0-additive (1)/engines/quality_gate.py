#!/usr/bin/env python3
import argparse, json, subprocess, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.'); ap.add_argument('--out',default='gate-report.json'); a=ap.parse_args(); root=Path(a.root); checks=[]
    for cmd in [['python3','scripts/validate.py','--root',str(root)],['python3','scripts/validate_expansion.py','--root',str(root)]]:
        r=subprocess.run(cmd,cwd=root,capture_output=True,text=True); checks.append({'command':' '.join(cmd),'exit_code':r.returncode,'output':(r.stdout+r.stderr)[-4000:]})
    status='PASS' if all(x['exit_code']==0 for x in checks) else 'FAIL'; out={'status':status,'checks':checks,'evidence':['quality gate executed locally']}; Path(a.out).write_text(json.dumps(out,indent=2)+'\n'); print(status+': quality gate'); return 0 if status=='PASS' else 1
if __name__=='__main__': sys.exit(main())
