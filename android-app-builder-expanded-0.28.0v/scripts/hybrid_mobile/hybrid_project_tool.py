#!/usr/bin/env python3
"""Inspect a mobile project and emit an Android+iOS implementation/evidence plan. Read-only."""
import argparse,json
from pathlib import Path
def inspect(root):
 names=[str(p.relative_to(root)).lower() for p in root.rglob('*') if p.is_file()]
 android=any(('build.gradle' in n or 'androidmanifest' in n or '/android' in n or n.startswith('android')) for n in names)
 ios=any(('xcodeproj' in n or 'xcworkspace' in n or n.endswith('.swift') or '/ios' in n or n.startswith('ios')) for n in names)
 shared=any(('shared' in n or '.kt' in n or 'kotlin' in n) for n in names)
 return {'root':str(root),'signals':{'android':android,'ios':ios,'shared':shared},'files':len(names),'platforms':['android']*android+['ios']*ios,'recommended_checks':(['shared-contracts','common-tests'] if shared else [])+(['gradle-compile','android-unit-ui'] if android else [])+(['xcode-build','ios-unit-ui'] if ios else [])+['separate-signing-artifacts','platform-release-evidence']}
def main():
 ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest='cmd',required=True); i=sub.add_parser('inspect'); i.add_argument('root',type=Path); i.add_argument('--output',type=Path,required=True); p=sub.add_parser('plan'); p.add_argument('profile',type=Path)
 a=ap.parse_args(); profile=inspect(a.root) if a.cmd=='inspect' else json.loads(a.profile.read_text())
 if a.cmd=='inspect': a.output.write_text(json.dumps(profile,indent=2)+'\n')
 else: print(json.dumps({'profile':profile,'sequence':['contract','shared','android','ios','evidence','release'], 'warnings':['do not treat Android success as iOS success','do not store signing secrets in source']},indent=2))
if __name__=='__main__': main()
