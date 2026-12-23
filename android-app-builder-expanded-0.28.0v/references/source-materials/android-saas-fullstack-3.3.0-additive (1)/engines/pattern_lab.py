#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True); ap.add_argument('--out',default='decisions.md'); a=ap.parse_args(); d=json.load(open(a.input,encoding='utf-8')); pats=d.get('patterns',[])
    if not pats: print('FAIL: patterns must be supplied',file=sys.stderr); return 2
    lines=['# Pattern decision','', '| Pattern | Build | Tests | Security | Complexity | Maintainability | Token cost | Total |','|---|---:|---:|---:|---:|---:|---:|---:|']
    best=None
    for p in pats:
        scores=[int(p.get(k,0)) for k in ['build','tests','security','complexity','maintainability','token_cost']]; total=sum(scores); lines.append('| '+str(p.get('name'))+' | '+' | '.join(map(str,scores))+' | '+str(total)+' |'); best=(total,p) if best is None or total>best[0] else best
    lines += ['', 'Selected: **'+str(best[1].get('name'))+'**', 'Evidence required before implementation: build, tests, security and preservation checks.']
    Path(a.out).write_text('\n'.join(lines)+'\n',encoding='utf-8'); print('PASS: selected '+str(best[1].get('name'))); return 0
if __name__=='__main__': sys.exit(main())
