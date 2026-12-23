import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from job_policy_model import JobLedger


class JobPolicyModelTests(unittest.TestCase):
    def setUp(self):
        self.ledger = JobLedger()

    def test_tenant_scoped_dedup_and_payload_conflict(self):
        a = self.ledger.submit('t-a', 'email', 'request-1', 'sha-a', 100)
        self.assertIs(a, self.ledger.submit('t-a', 'email', 'request-1', 'sha-a', 101))
        b = self.ledger.submit('t-b', 'email', 'request-1', 'sha-a', 101)
        self.assertNotEqual(a.id, b.id)
        with self.assertRaises(ValueError):
            self.ledger.submit('t-a', 'email', 'request-1', 'sha-b', 102)

    def test_retry_backoff_then_dead_letter_after_attempt_limit(self):
        j = self.ledger.submit('t-a', 'export', 'x', 'd', 0, max_attempts=2)
        token = self.ledger.claim(j.id, 'w1', 0)
        self.assertTrue(self.ledger.fail(j.id, token, 1, retryable=True))
        self.assertEqual(j.status, 'retry_wait')
        self.assertIsNone(self.ledger.claim(j.id, 'w2', 2))
        token2 = self.ledger.claim(j.id, 'w2', 3)
        self.assertTrue(self.ledger.fail(j.id, token2, 4, retryable=True))
        self.assertEqual(j.status, 'dead_letter')
        self.assertEqual(j.attempts, 2)

    def test_permanent_failure_dead_letters_without_retry(self):
        j = self.ledger.submit('t-a', 'export', 'x', 'd', 0)
        token = self.ledger.claim(j.id, 'w', 0)
        self.assertTrue(self.ledger.fail(j.id, token, 1, retryable=False))
        self.assertEqual(j.status, 'dead_letter')

    def test_expired_lease_reclaims_and_fences_stale_ack(self):
        j = self.ledger.submit('t-a', 'export', 'x', 'd', 0)
        stale = self.ledger.claim(j.id, 'w1', 0, lease_seconds=2)
        fresh = self.ledger.claim(j.id, 'w2', 1)
        self.assertIsNone(fresh)  # lease remains live
        fresh = self.ledger.claim(j.id, 'w2', 2)
        self.assertNotEqual(stale, fresh)
        self.assertFalse(self.ledger.complete(j.id, stale, 3))
        self.assertTrue(self.ledger.complete(j.id, fresh, 3))
        self.assertEqual(j.status, 'succeeded')

    def test_queued_cancel_is_terminal_active_cancel_is_cooperative(self):
        queued = self.ledger.submit('t-a', 'email', 'q', 'd', 0)
        self.assertEqual(self.ledger.cancel(queued.id, 1), 'cancelled')
        active = self.ledger.submit('t-a', 'export', 'a', 'd', 0)
        token = self.ledger.claim(active.id, 'w', 1)
        self.assertEqual(self.ledger.cancel(active.id, 2), 'cancel_requested')
        self.assertTrue(self.ledger.complete(active.id, token, 3))
        self.assertEqual(active.status, 'cancelled')

    def test_terminal_metadata_retention(self):
        j = self.ledger.submit('t-a', 'email', 'r', 'd', 0)
        token = self.ledger.claim(j.id, 'w', 0)
        self.ledger.complete(j.id, token, 0)
        self.assertEqual(self.ledger.purge(6 * 86400), 0)
        self.assertEqual(self.ledger.purge(8 * 86400), 1)


if __name__ == '__main__':
    unittest.main()
