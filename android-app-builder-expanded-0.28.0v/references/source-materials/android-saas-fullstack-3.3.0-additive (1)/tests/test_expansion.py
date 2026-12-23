import json, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PY=sys.executable

class ExpansionTests(unittest.TestCase):
    def run_cmd(self,*args):
        return subprocess.run([PY,*args],cwd=ROOT,text=True,capture_output=True)

    def test_validators_and_evals(self):
        self.assertEqual(self.run_cmd('scripts/validate.py','--root','.').returncode,0)
        self.assertEqual(self.run_cmd('scripts/validate_expansion.py','--root','.').returncode,0)
        self.assertEqual(self.run_cmd('evals/run_evals.py','--root','.','--out','/tmp/aasb-eval.json').returncode,0)

    def test_pipeline_and_contracts(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td); raw=d/'raw.json'; raw.write_text(json.dumps({'product':'demo','users':['teams'],'monetization':'subscription','backend':'provider-a','auth':'email','tenancy':'workspace','offline':'cache','ai':'provider-neutral','min_android':26,'release_channel':'internal','features':['backend','AI','Canva export']}))
            r=self.run_cmd('engines/orchestrator.py','--input',str(raw),'--root',str(ROOT),'--out',str(d/'orch.json'),'--state',str(d/'state.json'))
            self.assertEqual(r.returncode,0,r.stderr+r.stdout)
            out=json.loads((d/'orch.json').read_text()); self.assertEqual(out['status'],'READY'); self.assertIn('ai-rag',[x['agent'] for x in out['delegations']])

    def test_inspection_and_audit(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td)
            self.assertEqual(self.run_cmd('scripts/inventory.py','--root','.','--out',str(d/'inventory.json')).returncode,0)
            self.assertEqual(self.run_cmd('engines/repository_inspector.py','--root','.','--out',str(d/'map.json'),'--mermaid',str(d/'map.mmd')).returncode,0)
            self.assertEqual(self.run_cmd('engines/resource_audit.py','--out',str(d/'audit.json')).returncode,0)
            self.assertTrue(json.loads((d/'audit.json').read_text())['installation_authorized'] is False)

if __name__=='__main__': unittest.main()
