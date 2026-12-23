import copy
import json
import tempfile
import unittest
from pathlib import Path
from scripts.hybrid_mobile.supply_chain_policy import check

ROOT=Path(__file__).parents[2]

class SupplyChainPolicyTests(unittest.TestCase):
    def setUp(self):
        self.bundle=json.loads((ROOT/"templates/hybrid-mobile/supply-chain.example.json").read_text())
        self.policy=json.loads((ROOT/"templates/hybrid-mobile/supply-chain.policy.json").read_text())
    def test_complete_bundle_ready(self):
        self.assertEqual(check(self.bundle,self.policy)["decision"],"READY")
    def test_missing_sbom_needs_work(self):
        b=copy.deepcopy(self.bundle); b["supply_chain"]["sboms"].pop()
        r=check(b,self.policy); self.assertEqual(r["decision"],"NEEDS_WORK"); self.assertTrue(r["needs_work"])
    def test_denied_license_blocked(self):
        b=copy.deepcopy(self.bundle); b["supply_chain"]["sboms"][0]["licenses"]=["GPL-3.0-only"]
        self.assertEqual(check(b,self.policy)["decision"],"BLOCKED")
    def test_digest_mismatch_blocked(self):
        b=copy.deepcopy(self.bundle); b["supply_chain"]["sboms"][0]["artifact_sha256"]="f"*64
        self.assertEqual(check(b,self.policy)["decision"],"BLOCKED")
    def test_invalid_cyclonedx_serial_blocked(self):
        b=copy.deepcopy(self.bundle); b["supply_chain"]["sboms"][0]["serial_number"]="not-a-uuid"
        self.assertEqual(check(b,self.policy)["decision"],"BLOCKED")
    def test_attestation_failure_blocked(self):
        b=copy.deepcopy(self.bundle); b["evidence"][3]["status"]="failed"
        self.assertEqual(check(b,self.policy)["decision"],"BLOCKED")

if __name__=="__main__": unittest.main()
