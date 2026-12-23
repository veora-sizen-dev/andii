#!/usr/bin/env python3
import argparse, json, sys
from common import dump, package_root, require_contract

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True); ap.add_argument('--out',default='intake.json'); a=ap.parse_args()
    raw=json.load(open(a.input, encoding='utf-8'))
    required=['product','users','monetization','backend','auth','tenancy','offline','ai','min_android','release_channel']
    facts={k:raw[k] for k in required if k in raw}; facts['features']=raw.get('features',[]); gaps=[k for k in required if k not in raw or raw[k] in ('',None,[])]
    out={'facts':facts,'gaps':gaps,'conflicts':[],'next_questions':gaps[:5]}
    require_contract(out, package_root()/'schemas/intake.schema.json')
    dump(a.out,out); print(f'PASS: {len(facts)} facts, {len(gaps)} gaps'); return 0
if __name__=='__main__': sys.exit(main())
