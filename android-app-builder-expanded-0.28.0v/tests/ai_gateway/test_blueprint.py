from __future__ import annotations

import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/ai_gateway/validate_blueprint.py"
spec = importlib.util.spec_from_file_location("ai_gateway_policy", ROOT / "scripts/ai_gateway/policy.py")
policy = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = policy
spec.loader.exec_module(policy)


class BlueprintContractTests(unittest.TestCase):
    def test_validator_accepts_blueprint_offline(self):
        import subprocess
        result = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_public_request_contract_has_only_logical_task_and_no_provider_selection(self):
        schema = json.loads((ROOT / "references/ai-gateway/contracts/ai-response.schema.json").read_text())
        request = schema["$defs"]["request"]
        self.assertTrue({"task", "input", "stream", "max_output_tokens"}.issubset(request["required"]))
        self.assertFalse({"provider", "model", "provider_key", "api_key"} & set(request["properties"]))

    def test_usage_ledger_excludes_raw_prompt_completion_credentials_and_provider_errors(self):
        schema = json.loads((ROOT / "references/ai-gateway/contracts/usage-ledger-event.schema.json").read_text())
        properties = schema["properties"]
        self.assertTrue({"event_id", "request_id", "tenant_ref", "principal_ref", "usage", "cost", "reservation"}.issubset(schema["required"]))
        self.assertFalse({"prompt_text", "completion_text", "api_key", "authorization", "provider_error_body"} & set(properties))
        self.assertIn("not", schema)

    def test_stream_contract_has_ordering_identity_and_explicit_terminal_events(self):
        schema = json.loads((ROOT / "references/ai-gateway/contracts/ai-response.schema.json").read_text())
        event = schema["$defs"]["stream_event"]
        self.assertTrue({"request_id", "event_id", "sequence", "type"}.issubset(event["required"]))
        types = event["properties"]["type"]["enum"]
        self.assertTrue({"response.completed", "response.failed", "response.cancelled"}.issubset(types))

    def test_retry_is_bounded_and_never_after_output_or_cancel(self):
        self.assertTrue(policy.should_retry(failure_class="selected_5xx", attempts_used=1, max_attempts=2, deadline_remaining_ms=10, response_committed=False, cancelled=False))
        self.assertFalse(policy.should_retry(failure_class="selected_5xx", attempts_used=2, max_attempts=2, deadline_remaining_ms=10, response_committed=False, cancelled=False))
        self.assertFalse(policy.should_retry(failure_class="selected_5xx", attempts_used=1, max_attempts=2, deadline_remaining_ms=10, response_committed=True, cancelled=False))
        self.assertFalse(policy.should_retry(failure_class="selected_5xx", attempts_used=1, max_attempts=2, deadline_remaining_ms=10, response_committed=False, cancelled=True))
        self.assertFalse(policy.should_retry(failure_class="forbidden", attempts_used=1, max_attempts=2, deadline_remaining_ms=10, response_committed=False, cancelled=False))

    def test_fallback_requires_budget_policy_and_no_visible_output(self):
        base = dict(failure_class="rate_limited", fallbacks_used=0, max_fallbacks=1, response_committed=False, policy_check_passed=True, reservation_available=True)
        self.assertTrue(policy.may_fallback(**base))
        self.assertFalse(policy.may_fallback(**{**base, "reservation_available": False}))
        self.assertFalse(policy.may_fallback(**{**base, "policy_check_passed": False}))
        self.assertFalse(policy.may_fallback(**{**base, "response_committed": True}))
        self.assertFalse(policy.may_fallback(**{**base, "failure_class": "quota_exceeded"}))

    def test_reservation_covers_all_attempt_ceilings_and_margin(self):
        one = policy.worst_case_reservation_usd(attempts=1, input_tokens=100_000, output_tokens_per_attempt=1000, input_usd_per_million="1", output_usd_per_million="2")
        two = policy.worst_case_reservation_usd(attempts=2, input_tokens=100_000, output_tokens_per_attempt=1000, input_usd_per_million="1", output_usd_per_million="2")
        self.assertEqual(one, policy.Decimal("0.122400"))
        self.assertEqual(two, one * 2)
        with self.assertRaises(ValueError):
            policy.worst_case_reservation_usd(attempts=4, input_tokens=1, output_tokens_per_attempt=1, input_usd_per_million="1", output_usd_per_million="1")
        with self.assertRaises(ValueError):
            policy.worst_case_reservation_usd(attempts=1, input_tokens=1, output_tokens_per_attempt=1, input_usd_per_million="unknown", output_usd_per_million="1")
        with self.assertRaises(ValueError):
            policy.worst_case_reservation_usd(attempts=1, input_tokens=1, output_tokens_per_attempt=1, input_usd_per_million="NaN", output_usd_per_million="1")


if __name__ == "__main__":
    unittest.main()
