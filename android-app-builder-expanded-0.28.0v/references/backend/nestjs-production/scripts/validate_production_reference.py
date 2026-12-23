#!/usr/bin/env python3
"""Offline consistency checks; deliberately do not connect to PostgreSQL."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
V1 = (ROOT / 'migrations/V001__tenant_rls_baseline.sql').read_text()
V2 = (ROOT / 'migrations/V002__durable_idempotency_jobs_outbox.sql').read_text()
README = (ROOT / 'README.md').read_text()
CLAIM = (ROOT / 'snippets/claim-outbox.sql').read_text()
errors = []
for relation in ('app.tenants', 'app.memberships', 'app.orders'):
    if f'CREATE TABLE {relation}' not in V1:
        errors.append(f'baseline missing {relation}')
for relation in ('app.idempotency_records', 'app.background_jobs', 'app.outbox_events'):
    if f'CREATE TABLE {relation}' not in V2:
        errors.append(f'durable migration missing {relation}')
for relation in ('app.tenants', 'app.memberships', 'app.orders'):
    if f'ALTER TABLE {relation} FORCE ROW LEVEL SECURITY' not in V1:
        errors.append(f'baseline missing FORCE RLS on {relation}')
for relation in ('app.idempotency_records', 'app.background_jobs', 'app.outbox_events'):
    if f'ALTER TABLE {relation} FORCE ROW LEVEL SECURITY' not in V2:
        errors.append(f'durable migration missing FORCE RLS on {relation}')
for text, label in ((V1, 'V001'), (V2, 'V002')):
    executable_sql = re.sub(r'--[^\n]*', '', text)
    if re.search(r'\b(?:CREATE|ALTER)\s+ROLE\b[^;]*\bBYPASSRLS\b', executable_sql, re.IGNORECASE):
        errors.append(f'{label} must not grant BYPASSRLS')
if 'FOR UPDATE SKIP LOCKED' not in CLAIM:
    errors.append('relay claim lacks SKIP LOCKED')
if 'lease_token' not in CLAIM or 'tenant_id' not in V2:
    errors.append('missing lease fencing or tenant key')
for phrase in ('not a production-ready service', 'at-least-once', 'never use session-level', 'no postgresql server'):
    if phrase not in README.lower():
        errors.append(f'guide missing limitation/contract phrase: {phrase}')
if errors:
    print('\n'.join('FAIL: ' + e for e in errors), file=sys.stderr)
    raise SystemExit(1)
print('PASS: migration/RLS/lease/limitation static checks (no database execution)')
