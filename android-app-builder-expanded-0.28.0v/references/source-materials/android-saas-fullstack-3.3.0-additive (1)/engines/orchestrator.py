#!/usr/bin/env python3
import argparse, hashlib, json, subprocess, sys, tempfile, time
from pathlib import Path
from common import dump, load_json, require_contract, package_root

AGENT_BY_ROUTE={'intake':'intake','prompt-engineer':'prompt-engineer','architecture':'product-architect','android-ui':'android-compose','backend-data':'backend-data','ai-agents':'ai-rag','connectors':'integrations','canva-design':'canva-design','testing-qa':'testing-release','release':'testing-release'}

def invoke(root, args, cwd):
    return subprocess.run([sys.executable,*args],cwd=cwd,capture_output=True,text=True)

def main():
    ap=argparse.ArgumentParser(description='Run the additive engine pipeline with checkpoints; no installs or privileged actions')
    ap.add_argument('--input',required=True); ap.add_argument('--root',default='.'); ap.add_argument('--out',default='orchestration.json'); ap.add_argument('--state',default='state.json'); args=ap.parse_args()
    root=Path(args.root).resolve(); state_path=Path(args.state); work=Path(tempfile.mkdtemp(prefix='aasb-orch-'))
    evidence=[]
    def step(label, cmd):
        r=invoke(root,cmd,root); row={'step':label,'command':' '.join(cmd),'exit_code':r.returncode,'stdout':r.stdout[-2000:],'stderr':r.stderr[-2000:]}; evidence.append(row); return r.returncode==0
    intake=work/'intake.json'; spec=work/'spec.json'; plan=work/'plan.json'
    ok=step('intake',['engines/intake.py','--input',str(Path(args.input).resolve()),'--out',str(intake)])
    if ok: ok=step('prompt-compile',['engines/prompt_compiler.py','--input',str(intake),'--out',str(spec)])
    if ok: ok=step('route',['engines/router.py','--spec',str(spec),'--out',str(plan)])
    routes=load_json(plan)['routes'] if plan.exists() else []
    delegations=[]
    for index, route in enumerate(routes):
        agent=AGENT_BY_ROUTE.get(route,'orchestrator'); agent_path=root/'agents'/f'{agent}.md'
        if not agent_path.exists():
            ok=False; evidence.append({'step':'delegate:'+route,'exit_code':1,'stderr':f'missing specialist agent: {agent_path}'})
        delegations.append({'route':route,'agent':agent,'agent_file':str(agent_path.relative_to(root)),'prompt_sha256':hashlib.sha256(agent_path.read_bytes()).hexdigest() if agent_path.exists() else '','status':'READY' if agent_path.exists() else 'BLOCKED','depends_on':routes[index-1] if index else '','failure_recovery':'resume from this route; retry is idempotent'})
    old=load_json(state_path) if state_path.exists() else {'status':'READY','completed':[],'blocked':[],'attempts':{}}
    completed=list(old.get('completed',[])); status='READY' if ok else 'BLOCKED'
    out={'status':status,'phase':'pipeline','started_at':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'routes':routes,'delegations':delegations,'completed':completed,'blocked':[] if ok else ['pipeline'],'recovery':{'resume_from':'intake' if not intake.exists() else ('prompt-compile' if not spec.exists() else 'route'),'retry_safe':True},'evidence':evidence,'approval_required':['external installs','privileged scopes','destructive actions','release upload']}
    checkpoint={'status':status,'completed':completed,'blocked':out['blocked'],'attempts':old.get('attempts',{}),'next':routes[:1]}
    require_contract(checkpoint, package_root()/'schemas/state.schema.json')
    dump(args.out,out); dump(args.state,checkpoint)
    print(f'{status}: orchestrated {len(routes)} routes, evidence={args.out}')
    return 0 if ok else 2
if __name__=='__main__': sys.exit(main())
