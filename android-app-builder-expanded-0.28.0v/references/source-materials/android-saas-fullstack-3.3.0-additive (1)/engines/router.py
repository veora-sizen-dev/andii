#!/usr/bin/env python3
import argparse, json, sys
from common import dump, package_root, require_contract

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--spec',required=True); ap.add_argument('--out',default='execution-plan.json'); a=ap.parse_args(); s=json.load(open(a.spec,encoding='utf-8')); f=' '.join(map(str,s.get('features',[]))).lower(); routes=['orchestrator','intake','prompt-engineer','architecture','android-ui','testing-qa','release']
    if any(x in f for x in ['auth','database','backend','billing','supabase','firebase']): routes += ['backend-data']
    if any(x in f for x in ['ai','rag','vector','agent']): routes += ['ai-agents']
    if any(x in f for x in ['canva']): routes += ['connectors','canva-design']
    out={'routes':list(dict.fromkeys(routes)),'order':['intake','prompt-engineer','architecture','specialists','testing-qa','release'],'approvals':['external installs','privileged scopes','destructive actions','release upload'],'reason':'conditional feature matching'}
    require_contract(out, package_root()/'schemas/execution-plan.schema.json')
    dump(a.out,out); print('PASS: routes='+','.join(out['routes'])); return 0
if __name__=='__main__': sys.exit(main())
