import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "scripts" / "hybrid_mobile"))
import release_evidence_gate as gate


BASE = json.loads((Path(__file__).parents[2] / "templates" / "hybrid-mobile" / "release-evidence.example.json").read_text())


class ReleaseEvidenceGateTests(unittest.TestCase):
    def test_complete_bundle_is_ready(self):
        self.assertEqual(gate.evaluate(BASE)["decision"], "READY")

    def test_failed_required_check_is_blocked(self):
        bundle = copy.deepcopy(BASE)
        bundle["evidence"][1]["status"] = "failed"
        result = gate.evaluate(bundle)
        self.assertEqual(result["decision"], "BLOCKED")
        self.assertTrue(any(item["code"] == "failed-required" for item in result["blocking"]))

    def test_unverified_required_check_needs_work(self):
        bundle = copy.deepcopy(BASE)
        bundle["evidence"][2]["status"] = "unverified"
        result = gate.evaluate(bundle)
        self.assertEqual(result["decision"], "NEEDS_WORK")

    def test_android_evidence_cannot_satisfy_ios(self):
        bundle = copy.deepcopy(BASE)
        bundle["evidence"] = [e for e in bundle["evidence"] if e["platform"] != "ios"]
        result = gate.evaluate(bundle)
        self.assertEqual(result["decision"], "NEEDS_WORK")
        self.assertTrue(any(item["platform"] == "ios" for item in result["needs_work"]))

    def test_invalid_digest_is_blocked(self):
        bundle = copy.deepcopy(BASE)
        bundle["artifacts"][0]["sha256"] = "not-a-digest"
        result = gate.evaluate(bundle)
        self.assertEqual(result["decision"], "BLOCKED")
        self.assertTrue(any(item["code"] == "artifact-digest" for item in result["blocking"]))

    def test_provenance_is_not_security_claim(self):
        result = gate.evaluate(BASE)
        self.assertTrue(any("does not prove security" in item for item in result["limitations"]))


if __name__ == "__main__":
    unittest.main()
