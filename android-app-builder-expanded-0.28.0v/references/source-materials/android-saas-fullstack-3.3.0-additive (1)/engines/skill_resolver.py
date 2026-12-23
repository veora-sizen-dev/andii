#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True); ap.add_argument('--out',default='skills.lock.json'); a=ap.parse_args(); rows=json.load(open(a.input,encoding='utf-8'))
    missing=[i for i in rows if i.get('review') not in {'verified','reviewed'} or not i.get('pinned_ref')]
    out={'format':'android-saas-builder-lock-v1','skills':rows,'unresolved_count':len(missing),'policy':'No installation authorization is implied.'}; Path(a.out).write_text(json.dumps(out,indent=2)+'\n'); print(('BLOCKED' if missing else 'PASS')+f': {len(rows)} records, {len(missing)} unresolved'); return 2 if missing else 0
if __name__=='__main__': sys.exit(main())
