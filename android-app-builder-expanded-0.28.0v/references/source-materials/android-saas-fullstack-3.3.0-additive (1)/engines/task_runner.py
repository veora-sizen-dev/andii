#!/usr/bin/env python3
import argparse, json, sys, time
from common import dump, package_root, require_contract

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--plan',required=True); ap.add_argument('--state',default='state.json'); a=ap.parse_args(); p=json.load(open(a.plan,encoding='utf-8')); old={}
    require_contract(p, package_root()/'schemas/execution-plan.schema.json')
    try: old=json.load(open(a.state,encoding='utf-8'))
    except FileNotFoundError: pass
    completed=old.get('completed',[]); pending=[x for x in p.get('order',[]) if x not in completed]
    attempts=dict(old.get('attempts',{}))
    if pending: attempts[pending[0]]=int(attempts.get(pending[0],0))+1
    out={'status':'READY' if pending else 'COMPLETE','completed':completed,'blocked':old.get('blocked',[]),'attempts':attempts,'next':pending[:1],'updated_at':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
    require_contract(out, package_root()/'schemas/state.schema.json')
    dump(a.state,out); print('PASS: checkpointed '+out['status']+' next='+str(out['next'])); return 0
if __name__=='__main__': sys.exit(main())
