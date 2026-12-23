#!/usr/bin/env python3
import argparse, json, shutil, sys, zipfile
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.'); ap.add_argument('--out',default='dist'); a=ap.parse_args(); root=Path(a.root).resolve(); out=root/a.out; out.mkdir(exist_ok=True)
    required=['.claude-plugin/plugin.json','hooks/hooks.json','.mcp.json','registry/skills.lock.json','engines/quality_gate.py']
    missing=[x for x in required if not (root/x).exists()]
    if missing: print('FAIL: missing '+', '.join(missing),file=sys.stderr); return 2
    archive=out/'android-saas-builder.skill';
    if archive.exists(): archive.unlink()
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in root.rglob('*'):
            if p.is_file() and 'dist' not in p.parts and '__pycache__' not in p.parts: z.write(p,p.relative_to(root))
    manifest=out/'android-saas-builder-plugin.zip';
    if manifest.exists(): manifest.unlink()
    shutil.copy2(archive,manifest)
    print(f'PASS: wrote {archive} and {manifest}'); return 0
if __name__=='__main__': sys.exit(main())
