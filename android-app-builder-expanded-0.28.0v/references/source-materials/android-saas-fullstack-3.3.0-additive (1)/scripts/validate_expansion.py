#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path

ADDED = ['orchestrator','intake','prompt-engineer','find-skills','academic-deep-research','architecture','backend-data','android-ui','ai-agents','connectors','testing-qa','release','skill-runtime','plugin-manager','canva-design']

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default=Path(__file__).resolve().parents[1]); a=ap.parse_args(); r=Path(a.root); ok=True
    required=['.claude-plugin/plugin.json','hooks/hooks.json','.mcp.json','codex/AGENTS.md','codex/manifest.yaml','registry/skills.lock.json','schemas/delegation.schema.json','engines/environment_probe.py','engines/intake.py','engines/prompt_compiler.py','engines/router.py','engines/task_runner.py','engines/pattern_lab.py','engines/quality_gate.py','engines/skill_resolver.py','engines/packager.py','engines/orchestrator.py','engines/repository_inspector.py','engines/resource_audit.py','scripts/inventory.py']
    for x in required:
        if not (r/x).exists(): print('FAIL: missing '+x); ok=False
    added=[r/'skills'/x/'SKILL.md' for x in ADDED]; agents=list((r/'agents').glob('*.md'))
    if any(not p.exists() for p in added): print('FAIL: one or more additive routed skills are missing'); ok=False
    if len(agents)<12: print(f'FAIL: expected 12 agents, found {len(agents)}'); ok=False
    for p in added:
        if not p.exists(): continue
        t=p.read_text(encoding='utf-8')
        if not t.startswith('---\n') or 'name:' not in t or 'description:' not in t: print('FAIL: invalid additive frontmatter '+str(p)); ok=False
        if len(t.splitlines())>=500: print('FAIL: additive skill too long '+str(p)); ok=False
    try:
        json.load(open(r/'registry/skills.lock.json',encoding='utf-8'))
        json.load(open(r/'.claude-plugin/plugin.json',encoding='utf-8'))
        json.load(open(r/'hooks/hooks.json',encoding='utf-8'))
        json.load(open(r/'.mcp.json',encoding='utf-8'))
    except Exception as e: print('FAIL: invalid JSON: '+str(e)); ok=False
    plugin=json.load(open(r/'.claude-plugin/plugin.json',encoding='utf-8'))
    if plugin.get('skills') != './skills' or not (r/'skills').is_dir(): print('FAIL: Claude Code skills root is not portable'); ok=False
    codex=(r/'codex/manifest.yaml').read_text(encoding='utf-8')
    for marker in ('host: codex','status: portable-adapter','default_enabled: false','explicit_approval:'):
        if marker not in codex: print('FAIL: Codex adapter missing '+marker); ok=False
    if '"mcpServers": {}' not in (r/'.mcp.json').read_text(): print('FAIL: MCP is not empty by default'); ok=False
    print(('PASS' if ok else 'FAIL')+f': additive validation, {len(added)} new skills, {len(agents)} agents; preserved legacy config skills exempt')
    return 0 if ok else 1
if __name__=='__main__': sys.exit(main())
