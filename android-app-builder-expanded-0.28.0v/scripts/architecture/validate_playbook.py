#!/usr/bin/env python3
"""Offline validation for the 0.10.0 architecture reference layer."""
from __future__ import annotations
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
REQ = [
    ROOT / 'references/architecture-playbook/README.md',
    ROOT / 'references/architecture-playbook/c4-views.md',
    ROOT / 'references/architecture-playbook/domains-and-ownership.md',
    ROOT / 'references/architecture-playbook/failure-modes-and-versioning.md',
    ROOT / 'references/architecture-playbook/adr-template.md',
    ROOT / 'references/architecture-playbook/contracts/openapi.yaml',
    ROOT / 'references/architecture-playbook/contracts/asyncapi.yaml',
    ROOT / 'references/architecture-playbook/contracts/domain-envelope.schema.json',
    ROOT / 'references/architecture-playbook/dependency-map.json',
    ROOT / 'evals/architecture/cases-0.10.0.json',
]

def main() -> int:
    missing = [str(p.relative_to(ROOT)) for p in REQ if not p.is_file()]
    if missing:
        print('missing=' + ','.join(missing)); return 1
    for p in [REQ[7], REQ[8], REQ[9]]:
        json.loads(p.read_text())
    text = (ROOT / 'references/architecture-playbook/domains-and-ownership.md').read_text()
    required = ['Identity', 'Tenant/workspace', 'Plans/entitlements', 'Sessions/messages', 'Prompts', 'Tools', 'Files', 'Usage ledger', 'Jobs', 'Audit events', 'Support operations']
    absent = [x for x in required if x not in text]
    if absent:
        print('missing_domain_labels=' + ','.join(absent)); return 1
    dep = json.loads((ROOT / 'references/architecture-playbook/dependency-map.json').read_text())
    if not dep.get('forbidden_edges') or not dep.get('rules'):
        print('dependency_guardrails=missing'); return 1
    print(f'architecture_playbook=PASS files={len(REQ)} json=3 domain_labels={len(required)}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
