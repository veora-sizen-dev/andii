#!/usr/bin/env python3
import argparse, json, sys
from common import dump, package_root, require_contract

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True); ap.add_argument('--out',default='project-spec.json'); a=ap.parse_args(); d=json.load(open(a.input,encoding='utf-8'))
    if d.get('gaps'): print('FAIL: intake has unresolved gaps: '+', '.join(d['gaps']), file=sys.stderr); return 2
    facts=d.get('facts',d); product=facts.get('product',{}); product=product if isinstance(product,dict) else {'name':product}
    out={'product':product,'stack':{'android':'Kotlin + Jetpack Compose + Clean Architecture/MVVM','backend':facts.get('backend'),'auth':facts.get('auth'),'tenancy':facts.get('tenancy')},'features':facts.get('features',d.get('features',[])),'acceptance':['original validator passes','secrets absent','selected routes only']}
    require_contract(out, package_root()/'schemas/project-spec.schema.json')
    dump(a.out,out); print(f'PASS: wrote {a.out}'); return 0
if __name__=='__main__': sys.exit(main())
