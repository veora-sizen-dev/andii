import json,unittest
from pathlib import Path
class ContractTests(unittest.TestCase):
 def test_matrix_has_both_platforms_and_adapters(self):
  p=Path(__file__).parents[2]/"references/hybrid-mobile/compatibility-matrix.json"; d=json.loads(p.read_text()); self.assertIn("android",d["platforms"]); self.assertIn("ios",d["platforms"]); self.assertTrue(all("android" in x and "ios" in x for x in d["adapters"].values()))
 def test_evidence_is_separate(self):
  d=json.loads((Path(__file__).parents[2]/"references/hybrid-mobile/compatibility-matrix.json").read_text()); self.assertNotEqual(d["platforms"]["android"]["evidence"],d["platforms"]["ios"]["evidence"])
if __name__=="__main__": unittest.main()
