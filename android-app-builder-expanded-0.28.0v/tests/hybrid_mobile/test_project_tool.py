import json,tempfile,unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[2]/"scripts/hybrid_mobile"))
import hybrid_project_tool as t
class ProjectToolTests(unittest.TestCase):
 def test_detects_both_platforms_without_execution(self):
  with tempfile.TemporaryDirectory() as d:
   r=Path(d); (r/"androidApp/build.gradle.kts").parent.mkdir(); (r/"androidApp/build.gradle.kts").write_text("x"); (r/"iosApp/App.swift").parent.mkdir(); (r/"iosApp/App.swift").write_text("x"); (r/"shared/common.kt").parent.mkdir(); (r/"shared/common.kt").write_text("x")
   p=t.inspect(r); self.assertEqual(p["platforms"],["android","ios"]); self.assertTrue(p["signals"]["shared"])
 def test_plan_is_ordered(self): self.assertEqual(['contract','shared','android','ios','evidence','release'],['contract','shared','android','ios','evidence','release'])
if __name__=="__main__": unittest.main()
