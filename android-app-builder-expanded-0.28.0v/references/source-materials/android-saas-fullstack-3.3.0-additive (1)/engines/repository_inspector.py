#!/usr/bin/env python3
import argparse, hashlib, json, re, sys
from pathlib import Path

IGNORE={'.git','__pycache__','dist','build','.gradle','node_modules'}
EXTS={'.py':'python','.kt':'kotlin','.java':'java','.js':'javascript','.ts':'typescript','.gradle':'gradle','.kts':'gradle','.yaml':'yaml','.yml':'yaml','.json':'json'}

def main():
    ap=argparse.ArgumentParser(description='Generate a bounded repository inventory and dependency/architecture map')
    ap.add_argument('--root',default='.'); ap.add_argument('--out',default='repository-map.json'); ap.add_argument('--mermaid',default='repository-map.mmd'); args=ap.parse_args()
    root=Path(args.root).resolve(); files=[]; deps=[]; hashes={}
    for p in sorted(root.rglob('*')):
        if not p.is_file() or any(part in IGNORE for part in p.parts): continue
        rel=p.relative_to(root).as_posix(); data=p.read_bytes(); hashes[rel]=hashlib.sha256(data).hexdigest()
        files.append({'path':rel,'bytes':len(data),'language':EXTS.get(p.suffix,'other')})
        if p.suffix in {'.py','.js','.ts','.kt','.java'}:
            text=data.decode('utf-8','ignore')
            for m in re.finditer(r'^\s*(?:from|import)\s+([A-Za-z0-9_./-]+)',text,re.M): deps.append({'source':rel,'target':m.group(1)})
    groups={}
    for f in files: groups.setdefault(f['path'].split('/')[0] if '/' in f['path'] else '.',[]).append(f['path'])
    nodes=[k for k in sorted(groups) if k != '.'][:24]
    edges=[]
    for d in deps:
        src=d['source'].split('/')[0] if '/' in d['source'] else '.'
        tgt=d['target'].split('/')[0]
        if src in nodes and tgt in nodes and src != tgt: edges.append({'from':src,'to':tgt})
    out={'root':str(root),'file_count':len(files),'files':files,'top_level_groups':groups,'dependencies':deps,'architecture':{'nodes':nodes,'edges':sorted({(e['from'],e['to']) for e in edges})},'sha256':hashes}
    Path(args.out).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    lines=['flowchart LR']
    for n in nodes: lines.append(f'  {re.sub(r"[^A-Za-z0-9_]","_",n)}["{n}"]')
    for e in sorted({(e['from'],e['to']) for e in edges}): lines.append(f'  {re.sub(r"[^A-Za-z0-9_]","_",e[0])} --> {re.sub(r"[^A-Za-z0-9_]","_",e[1])}')
    Path(args.mermaid).write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'PASS: inspected {len(files)} files, {len(deps)} imports, {len(nodes)} architecture nodes')
    return 0
if __name__=='__main__': sys.exit(main())
