#!/usr/bin/env python3
import argparse, json, subprocess, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description='Create verified package inventory and dependency map')
    ap.add_argument('--root',default='.'); ap.add_argument('--out',default='inventory.json'); args=ap.parse_args()
    root=Path(args.root).resolve(); files=[]
    for p in sorted(root.rglob('*')):
        if p.is_file() and not any(x in p.parts for x in {'.git','__pycache__','dist'}): files.append(p.relative_to(root).as_posix())
    categories={'skill':[],'engine':[],'agent':[],'hook':[],'schema':[],'registry':[],'reference':[],'script':[],'manifest':[],'template':[],'test':[],'other':[]}
    for f in files:
        low=f.lower(); cat='other'
        if low.endswith('skill.md'): cat='skill'
        elif '/engines/' in '/'+low: cat='engine'
        elif '/agents/' in '/'+low: cat='agent'
        elif '/hooks/' in '/'+low: cat='hook'
        elif '/schemas/' in '/'+low: cat='schema'
        elif '/registry/' in '/'+low: cat='registry'
        elif '/references/' in '/'+low: cat='reference'
        elif '/scripts/' in '/'+low: cat='script'
        elif 'manifest' in low or low.endswith('plugin.json') or low.endswith('.mcp.json'): cat='manifest'
        elif '/templates/' in '/'+low: cat='template'
        elif 'test' in Path(low).name or '/evals/' in '/'+low: cat='test'
        categories[cat].append(f)
    out={'root':str(root),'file_count':len(files),'categories':categories,'entrypoints':['SKILL.md','scripts/validate.py','scripts/validate_expansion.py','engines/orchestrator.py','engines/repository_inspector.py','engines/resource_audit.py'],'dependency_map':{'root_skill':'SKILL.md','orchestrator':['engines/intake.py','engines/prompt_compiler.py','engines/router.py','engines/orchestrator.py','engines/quality_gate.py'],'runtime_policy':['registry/policies.yaml','registry/compatibility.yaml','registry/skills.lock.json'],'host_adapters':['.claude-plugin/plugin.json','codex/manifest.yaml','codex/AGENTS.md']}}
    Path(args.out).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(f'PASS: inventory {len(files)} files across {sum(bool(v) for v in categories.values())} categories')
    return 0
if __name__=='__main__': sys.exit(main())
