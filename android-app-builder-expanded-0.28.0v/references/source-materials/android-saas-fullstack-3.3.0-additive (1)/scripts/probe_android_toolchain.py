#!/usr/bin/env python3
"""Report Android build-tool availability without installing or changing anything."""
import json, os, shutil, subprocess
from pathlib import Path

def version(command):
    try:
        p=subprocess.run([command, '--version'], capture_output=True, text=True, timeout=5)
        return {'present': True, 'path': shutil.which(command), 'returncode': p.returncode, 'output': (p.stdout+p.stderr).strip()[:500]}
    except FileNotFoundError:
        return {'present': False, 'path': None}
    except Exception as e:
        return {'present': True, 'path': shutil.which(command), 'error': type(e).__name__}

def main():
    sdk=os.environ.get('ANDROID_HOME') or os.environ.get('ANDROID_SDK_ROOT')
    result={'probe':'android-toolchain','installation_attempted':False,'claims_build':False,'android_sdk':{'env':sdk,'present':bool(sdk and Path(sdk).exists())},'commands':{c:version(c) for c in ('java','gradle','adb')},'status':'observed_only'}
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0
if __name__=='__main__': raise SystemExit(main())
