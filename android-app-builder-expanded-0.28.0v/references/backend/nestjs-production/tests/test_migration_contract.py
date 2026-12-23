import unittest
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class MigrationContractTests(unittest.TestCase):
    def test_migrations_are_ordered_and_force_rls(self):
        names = sorted(p.name for p in (ROOT / 'migrations').glob('V*__*.sql'))
        self.assertEqual(names, [
            'V001__tenant_rls_baseline.sql',
            'V002__durable_idempotency_jobs_outbox.sql',
        ])
        for name in names:
            sql = (ROOT / 'migrations' / name).read_text()
            self.assertIn('ENABLE ROW LEVEL SECURITY', sql)
            self.assertIn('FORCE ROW LEVEL SECURITY', sql)
            executable_sql = re.sub(r'--[^\n]*', '', sql)
            self.assertNotRegex(executable_sql, r'\b(?:CREATE|ALTER)\s+ROLE\b[^;]*\bBYPASSRLS\b')

    def test_durable_relations_are_present(self):
        sql = (ROOT / 'migrations/V002__durable_idempotency_jobs_outbox.sql').read_text()
        for relation in ('idempotency_records', 'background_jobs', 'outbox_events'):
            self.assertIn(f'CREATE TABLE app.{relation}', sql)
        self.assertIn('UNIQUE (tenant_id, job_type, dedupe_key)', sql)
        self.assertIn('PRIMARY KEY (tenant_id, actor_id, route_key, idempotency_key)', sql)

    def test_guide_never_calls_scaffold_production_ready(self):
        text = (ROOT / 'README.md').read_text().lower()
        self.assertIn('not a production-ready service', text)
        self.assertIn('no bullmq end-to-end integration', text)
        self.assertIn('not a penetration test', text)


if __name__ == '__main__':
    unittest.main()
