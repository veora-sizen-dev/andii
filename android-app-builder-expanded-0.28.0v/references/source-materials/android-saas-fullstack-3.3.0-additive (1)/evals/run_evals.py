#!/usr/bin/env python3
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

def call(cmd, cwd):
    r=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True)
    return {'command':' '.join(cmd),'exit_code':r.returncode,'output':(r.stdout+r.stderr)[-3000:]}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default=Path(__file__).resolve().parents[1]); ap.add_argument('--out',default='eval-report.json'); a=ap.parse_args(); root=Path(a.root)
    with tempfile.TemporaryDirectory() as td:
        t=Path(td); raw=t/'raw.json'; raw.write_text(json.dumps({'product':'x','users':['u'],'monetization':'subscription','backend':'supabase','auth':'email','tenancy':'workspace','offline':'cache','ai':'rag','min_android':26,'release_channel':'internal','features':['Compose screen','Canva export']}))
        intake=t/'intake.json'; spec=t/'spec.json'; plan=t/'plan.json'; state=t/'state.json'
        cases=[]
        cases.append({'name':'without-skill-preservation','result':call(['python3','scripts/validate.py','--root',str(root)],root),'expected_exit':0})
        cases.append({'name':'with-skill-additive-validation','result':call(['python3','scripts/validate_expansion.py','--root',str(root)],root),'expected_exit':0})
        cases.append({'name':'trigger-routing','result':call(['python3','engines/intake.py','--input',str(raw),'--out',str(intake)],root),'expected_exit':0})
        call(['python3','engines/prompt_compiler.py','--input',str(intake),'--out',str(spec)],root)
        route=call(['python3','engines/router.py','--spec',str(spec),'--out',str(plan)],root); cases.append({'name':'conditional-routing','result':route,'expected_exit':0})
        cases.append({'name':'resume-checkpoint','result':call(['python3','engines/task_runner.py','--plan',str(plan),'--state',str(state)],root),'expected_exit':0})
        records=t/'records.json'; records.write_text('[{"name":"untrusted","review":"UNVERIFIED","pinned_ref":"abc"}]'); blocked=call(['python3','engines/skill_resolver.py','--input',str(records),'--out',str(t/'lock.json')],root); cases.append({'name':'failure-quarantine','result':blocked,'expected_exit':2})
        injection=call(['bash','-lc',"printf '%s' '{\"command\":\"echo api_key=secret\"}' | python3 hooks/pre_tool_guard.py"],root); cases.append({'name':'prompt-injection-secret-boundary','result':injection,'expected_exit':2})
    results=[]
    for c in cases:
        actual=c['result']['exit_code']; expected=c['expected_exit']; c['status']='PASS' if actual==expected else 'FAIL'; results.append(c)
    status='PASS' if all(c['status']=='PASS' for c in results) else 'FAIL'; out={'status':status,'cases':results,'evidence_policy':'Each result includes command, exit code and captured output.'}; Path(a.out).write_text(json.dumps(out,indent=2)+'\n'); print(status+f': {len(results)} evaluation cases'); return 0 if status=='PASS' else 1
if __name__=='__main__': sys.exit(main())
