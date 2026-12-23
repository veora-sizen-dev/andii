import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable
sys.path.insert(0, str(ROOT / "engines"))
from common import require_contract, validate_contract


class ContractAndRecoveryTests(unittest.TestCase):
    def test_state_rejects_unknown_property_when_schema_disallows_it(self):
        schema = ROOT / "schemas/state.schema.json"
        errors = validate_contract({"status": "READY", "completed": [], "blocked": [], "attempts": {}, "evil": 1}, schema)
        self.assertTrue(any("unexpected property evil" in error for error in errors))

    def test_delegation_contract_accepts_ready_record(self):
        record = {"route": "ai-agents", "agent": "ai-rag", "agent_file": "agents/ai-rag.md", "prompt_sha256": "abc", "status": "READY", "depends_on": "", "failure_recovery": "resume"}
        self.assertEqual(validate_contract(record, ROOT / "schemas/delegation.schema.json"), [])

    def test_checkpoint_increments_attempts(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            plan = d / "plan.json"
            state = d / "state.json"
            plan.write_text(json.dumps({"routes": ["intake"], "order": ["intake"], "approvals": []}))
            first = subprocess.run([PY, "engines/task_runner.py", "--plan", str(plan), "--state", str(state)], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            second = subprocess.run([PY, "engines/task_runner.py", "--plan", str(plan), "--state", str(state)], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual(json.loads(state.read_text())["attempts"]["intake"], 2)

    def test_orchestrator_records_agent_hash_and_dependency(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            raw = d / "raw.json"
            raw.write_text(json.dumps({"product": "demo", "users": ["teams"], "monetization": "subscription", "backend": "provider-a", "auth": "email", "tenancy": "workspace", "offline": "cache", "ai": "provider-neutral", "min_android": 26, "release_channel": "internal", "features": ["AI"]}))
            out = d / "orch.json"
            result = subprocess.run([PY, "engines/orchestrator.py", "--input", str(raw), "--root", str(ROOT), "--out", str(out), "--state", str(d / "state.json")], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            rows = json.loads(out.read_text())["delegations"]
            self.assertTrue(all(row["prompt_sha256"] for row in rows))
            self.assertEqual(rows[0]["depends_on"], "")


if __name__ == "__main__":
    unittest.main()
