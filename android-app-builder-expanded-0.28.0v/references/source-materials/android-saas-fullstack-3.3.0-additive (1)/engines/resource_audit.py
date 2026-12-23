#!/usr/bin/env python3
import argparse, json, re, sys, urllib.request
from pathlib import Path
from urllib.parse import urlparse

def main():
    ap=argparse.ArgumentParser(description='Audit external resources without installing or enabling them')
    ap.add_argument('--manifest',default='manifests/install.yaml'); ap.add_argument('--lock',default='registry/skills.lock.json'); ap.add_argument('--out',default='resource-audit.json'); ap.add_argument('--verify-urls',action='store_true'); args=ap.parse_args()
    manifest=Path(args.manifest).read_text(encoding='utf-8'); lock=json.loads(Path(args.lock).read_text(encoding='utf-8'))
    urls=sorted(set(re.findall(r'https?://[^\s`<>]+',manifest)))
    checks=[]
    for url in urls:
        parsed=urlparse(url); row={'url':url,'host':parsed.netloc,'path':parsed.path,'status':'UNVERIFIED','license':'UNVERIFIED','provenance':'manifest','approval':'REQUIRED'}
        if args.verify_urls:
            try:
                req=urllib.request.Request(url,method='HEAD',headers={'User-Agent':'android-saas-builder-resource-audit/1'})
                with urllib.request.urlopen(req,timeout=8) as r: row['status']='RESOLVES'; row['http_status']=r.status
            except Exception as exc: row['error']=str(exc)
            if row['status'] != 'RESOLVES':
                try:
                    req=urllib.request.Request(url,method='GET',headers={'User-Agent':'android-saas-builder-resource-audit/1'})
                    with urllib.request.urlopen(req,timeout=8) as r: row['status']='RESOLVES_GET'; row['http_status']=r.status
                except Exception as exc: row['get_error']=str(exc)
        checks.append(row)
    quarantined=[]; lock_findings=[]
    for item in lock.get('skills',[]):
        if item.get('review') not in {'verified','reviewed'} or not item.get('pinned_ref'):
            name=item.get('name','unnamed'); quarantined.append(name); lock_findings.append({'name':name,'reason':'missing reviewed status or immutable pin','loadable':False})
    out={'status':'PASS','installation_authorized':False,'urls':checks,'lock_records':len(lock.get('skills',[])),'quarantined':quarantined,'lock_findings':lock_findings,'approval_required':['installation','MCP enablement','privileged scopes','destructive actions'],'notes':['URL resolution is evidence only, not license or security approval.','No resource is installed or enabled by this audit.','License and provenance remain UNVERIFIED until independently reviewed.']}
    Path(args.out).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(f'PASS: audited {len(urls)} URLs; quarantined {len(quarantined)} records; installation remains disabled')
    return 0
if __name__=='__main__': sys.exit(main())
