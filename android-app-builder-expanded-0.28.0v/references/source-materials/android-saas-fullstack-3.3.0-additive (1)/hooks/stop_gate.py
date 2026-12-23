#!/usr/bin/env python3
import json, os, sys

def main():
    try: data=json.load(sys.stdin)
    except Exception: return 0
    if os.environ.get('ANDROID_SAAS_STOP_GUARD') == '1': return 0
    status=str(data.get('gate_status', data.get('status',''))).upper()
    if status in {'FAIL','BLOCKED'} and data.get('completion_claim'):
        print('BLOCKED: completion claim rejected while the current quality gate is not passing.', file=sys.stderr); return 2
    return 0
if __name__ == '__main__': sys.exit(main())
