#!/usr/bin/env python3
import argparse, shutil, socket, sys
from pathlib import Path
from common import dump, run

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--out', default='environment.json'); a=ap.parse_args()
    tools={x: shutil.which(x) is not None for x in ['git','python3','java','gradle','adb','sdkmanager']}
    result={'platform':{'system':__import__('platform').system(),'release':__import__('platform').release(),'machine':__import__('platform').machine()},'tools':tools,'network':{'dns':socket.gethostbyname('localhost')=='127.0.0.1'},'commands':[run(['git','--version']),run(['python3','--version'])]}
    dump(a.out,result); print(f'PASS: wrote {a.out}'); return 0
if __name__=='__main__': sys.exit(main())
