import json, tempfile, unittest, zipfile
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[2]/"scripts/global_elite"))
import global_elite_tool as tool
class GlobalEliteTests(unittest.TestCase):
 def test_inventory_covers_files_and_archive_members(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); (root/"README.md").write_text("Android backend testing")
   with zipfile.ZipFile(root/"demo.zip","w") as z: z.writestr("SKILL.md","agent security")
   g=tool.inventory(root); self.assertEqual(g["summary"]["files"],2); self.assertEqual(g["summary"]["archive_members"],1); self.assertEqual(g["archives"][0]["zip_test"],"PASS")
 def test_recipes_are_deterministic_and_sufficient(self):
  ids=[x["id"] for x in tool.RECIPE]
  self.assertGreaterEqual(len(ids),5); self.assertEqual(len(ids),len(set(ids)))
if __name__=="__main__": unittest.main()
