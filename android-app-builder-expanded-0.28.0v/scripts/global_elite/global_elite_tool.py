#!/usr/bin/env python3
"""Global Elite Tool: read-only workspace capability graph and execution planner.
Never imports, executes, installs, or dynamically loads workspace content.
"""
from __future__ import annotations
import argparse, hashlib, json, re, zipfile
from pathlib import Path

TEXT={'.md','.txt','.json','.yaml','.yml','.toml','.xml','.kt','.kts','.py','.ts','.tsx','.js','.mjs','.sh','.gradle','.properties','.skill'}
RECIPE=[
 {"id":"android-saas-studio","name":"Native Android SaaS studio","requires":["android","ui","backend","testing"],"uses":["android-app-builder-expanded-0.15","ui-ux-pro-max-skill-main (1).zip","Global_AI_SaaS_FullStack_Expanded"],"outcome":"Compose client, authenticated SaaS API, adaptive UX, and regression gates"},
 {"id":"secure-agent-factory","name":"Secure agent factory","requires":["agent","ai","security","backend"],"uses":["ECC-main (1).zip","manus-skills-main.zip","tokeneconomizer.skill","Global_AI_SaaS_FullStack_Expanded"],"outcome":"Bounded server-side agent workflows with provenance, approvals, budgets, and tenant controls"},
 {"id":"browser-release-lab","name":"Browser release lab","requires":["browser","testing","automation","web"],"uses":["playwright-main.zip","gstack-main.zip","rea-main.zip"],"outcome":"Evidence-driven browser checks, release diagnostics, and repeatable acceptance flows"},
 {"id":"document-intelligence-pipeline","name":"Document intelligence pipeline","requires":["documents","ai","provenance","automation"],"uses":["markitdown.skill","craft-anything-main.zip","Global_AI_SaaS_FullStack_Expanded"],"outcome":"Convert, classify, trace, and route heterogeneous documents without losing source lineage"},
 {"id":"skill-factory","name":"Skill and plugin factory","requires":["skills","packaging","testing","provenance"],"uses":["find-skills.skill","skill-main.zip","skills-main (13).zip","ECC-main (1).zip","android-app-builder-expanded-0.15"],"outcome":"Discover, compose, validate, preserve, and package installable skill capabilities"},
 {"id":"token-aware-lab","name":"Token-aware engineering lab","requires":["token","planning","analysis","skills"],"uses":["tokeneconomizer.skill","ECC-main (1).zip","android-app-builder-expanded-0.15"],"outcome":"Route context economically while keeping evidence, checkpoints, and reproducibility"}
]
def sha(p):
 h=hashlib.sha256();
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def terms(name, text=''):
 s=(name+' '+text).lower(); out=[]
 for key,vals in {'android':['android','kotlin','compose','wear','xr'], 'ui':['ui','ux','design','compose'], 'backend':['backend','nest','postgres','api','saas','database'], 'ai':['ai','llm','agent','model','inference'], 'agent':['agent','workflow','orchestration'], 'security':['security','auth','tenant','policy','safe'], 'testing':['test','eval','qa','validation','playwright'], 'browser':['browser','playwright','web'], 'automation':['automation','workflow','script'], 'documents':['document','pdf','word','markdown','office'], 'provenance':['provenance','audit','source','manifest','license'], 'skills':['skill','plugin','agent'], 'packaging':['package','archive','zip','release'], 'token':['token','context','economizer'], 'planning':['plan','roadmap','architecture']}.items():
  if any(v in s for v in vals): out.append(key)
 return sorted(set(out))
def text_hint(p):
 if p.suffix.lower() not in TEXT or p.stat().st_size>2_000_000: return ''
 try:
  return p.read_text(errors='ignore')[:1200]
 except OSError: return ''
def file_node(p,root,kind='file',member=None):
 rel=str(p.relative_to(root)) if p.is_relative_to(root) else str(p)
 hint=text_hint(p) if member is None else ''
 return {'id':hashlib.sha1((kind+':'+rel+(':'+member if member else '')).encode()).hexdigest()[:16],'path':rel,'kind':kind,'member':member,'bytes':p.stat().st_size,'sha256':sha(p) if member is None else None,'text_hint':hint[:400],'capabilities':terms(rel,hint)}
def inventory(root):
 nodes=[]; archives=[]
 for p in sorted(root.rglob('*')):
  if p.is_file():
   n=file_node(p,root); nodes.append(n)
   try:
    with zipfile.ZipFile(p) as z:
     members=[i for i in z.infolist() if not i.is_dir()]; bad=z.testzip(); arc={'path':str(p.relative_to(root)),'sha256':n['sha256'],'zip_test':'PASS' if bad is None else 'FAIL:'+str(bad),'members':len(members),'member_files':[]}
     for i in members: arc['member_files'].append({'path':i.filename,'bytes':i.file_size,'sha256':hashlib.sha256(z.read(i)).hexdigest(),'capabilities':terms(i.filename)})
     archives.append(arc)
   except (zipfile.BadZipFile,OSError): pass
 edges=[]
 for i,a in enumerate(nodes):
  for b in nodes[i+1:]:
   common=sorted(set(a['capabilities'])&set(b['capabilities']))
   if len(common)>=2: edges.append({'from':a['id'],'to':b['id'],'shared_capabilities':common})
 return {'schema':'global-elite-workspace/1','root':str(root),'nodes':nodes,'archives':archives,'recipes':RECIPE,'edges':edges,'summary':{'files':len(nodes),'archives':len(archives),'archive_members':sum(x['members'] for x in archives),'edges':len(edges),'recipes':len(RECIPE)}}
def main():
 ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest='cmd',required=True)
 i=sub.add_parser('inventory'); i.add_argument('root',type=Path); i.add_argument('--output',type=Path,required=True)
 q=sub.add_parser('query'); q.add_argument('graph',type=Path); q.add_argument('terms',nargs='+')
 p=sub.add_parser('plan'); p.add_argument('graph',type=Path); p.add_argument('--goal',required=True)
 a=ap.parse_args()
 if a.cmd=='inventory':
  g=inventory(a.root); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(g,indent=2,ensure_ascii=False)+'\n'); print(json.dumps(g['summary'],indent=2))
 elif a.cmd=='query':
  g=json.loads(a.graph.read_text()); want=set(a.terms); hits=[n for n in g['nodes'] if want & set(n['capabilities'])]; print(json.dumps(hits,indent=2))
 else:
  g=json.loads(a.graph.read_text()); words=set(terms(a.goal,a.goal)); ranked=[]
  for r in g['recipes']:
   score=len(words & set(r['requires'])); ranked.append((score,r))
  print(json.dumps({'goal':a.goal,'recommended':[{**r,'match_score':s} for s,r in sorted(ranked,key=lambda x:(-x[0],x[1]['id']))]},indent=2))
if __name__=='__main__': main()
