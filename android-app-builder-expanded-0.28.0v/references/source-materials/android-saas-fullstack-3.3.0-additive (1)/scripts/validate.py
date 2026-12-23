#!/usr/bin/env python3
import argparse, re, sys
from pathlib import Path
from urllib.parse import urlparse

def fail(msg):
    print('FAIL:', msg); return False

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default=Path(__file__).resolve().parents[1]); args=ap.parse_args(); root=Path(args.root); ok=True
    skill=root/'SKILL.md'
    text=skill.read_text() if skill.exists() else ''
    if not text.startswith('---\n'): ok=fail('SKILL.md missing YAML frontmatter') and ok
    else:
        fm=text.split('---\n',2)[1]
        for key in ('name:','description:'):
            if key not in fm: ok=fail(f'missing frontmatter {key}') and ok
        if '[TODO' in fm: ok=fail('TODO remains in frontmatter') and ok
    if len(text.splitlines())>=500: ok=fail('SKILL.md must stay under 500 lines') and ok
    catalogs=['backend.md','frontend-ui-ux.md','database.md','ai-agent-layer.md','connectors.md','devops-qa.md']
    for name in catalogs:
        p=root/'references'/name
        if not p.exists(): ok=fail(f'missing catalog {name}') and ok; continue
        s=p.read_text(); urls=re.findall(r'https?://[^)\s>]+',s); count=len(set(urls))
        if count<40: ok=fail(f'{name}: only {count} URLs; requires at least 40') and ok
        if 'UNVERIFIED' not in s: ok=fail(f'{name}: missing explicit UNVERIFIED policy') and ok
        print(f'{name}: {count} unique URLs')
    specialized = list((root/'vendor/specialized').glob('*/SKILL.md')) if (root/'vendor/specialized').exists() else []
    bundles = list((root/'vendor/bundles').glob('*.skill')) if (root/'vendor/bundles').exists() else []
    # A skill may be deliberately retained as a quarantined bundle without an
    # expanded SKILL.md tree. Count either representation, while continuing to
    # validate the audit file and requiring bundles for any extracted copies.
    if max(len(specialized), len(bundles)) < 20:
        ok=fail(f'expected at least 20 specialized SKILL.md files or quarantined bundles; found {len(specialized)} files and {len(bundles)} bundles') and ok
    if specialized and len(bundles) < len(specialized): ok=fail('every injected SKILL.md should have a matching .skill bundle') and ok
    if not (root/'vendor/SPECIALIZED-AUDIT.md').exists(): ok=fail('missing specialized audit') and ok
    print(f'injected specialized skills: {len(specialized)} SKILL.md files, {len(bundles)} bundles (quarantined bundles count when expanded copies are intentionally absent)')
    curated = list((root/'vendor/curated').glob('*/**/SKILL.md')) if (root/'vendor/curated').exists() else []
    curated_bundles = list((root/'vendor/curated-bundles').glob('*.skill')) if (root/'vendor/curated-bundles').exists() else []
    if len(curated) < 17: ok=fail(f'expected at least 17 curated repository SKILL.md files, found {len(curated)}') and ok
    if len(curated_bundles) < len(curated): ok=fail('every curated repository SKILL.md should have a matching .skill bundle') and ok
    if not (root/'vendor/CURATED-ADDITIONAL-AUDIT.md').exists(): ok=fail('missing curated additional audit') and ok
    if not (root/'references/skill-ecosystem-governance.md').exists(): ok=fail('missing skill ecosystem governance reference') and ok
    print(f'curated repository skills: {len(curated)} SKILL.md files, {len(curated_bundles)} bundles')
    for rel in ['vendor/find-skills/SKILL.md','vendor/academic-deep-research/SKILL.md','vendor/AUDIT.md','interview/questions.yaml','manifests/install.yaml','RESEARCH-REPORT.md']:
        if not (root/rel).exists(): ok=fail(f'missing required file {rel}') and ok
    if not ok: return 1
    print('PASS: package structure, frontmatter, vendor files, and catalog thresholds validated')
    return 0
if __name__=='__main__': sys.exit(main())
