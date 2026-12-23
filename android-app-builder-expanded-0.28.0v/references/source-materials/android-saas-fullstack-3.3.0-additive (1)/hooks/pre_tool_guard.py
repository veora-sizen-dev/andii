#!/usr/bin/env python3
import json, os, sys
from pathlib import Path

def main():
    try: data=json.load(sys.stdin)
    except Exception as exc:
        print(f'BLOCKED: invalid hook input: {exc}', file=sys.stderr); return 2
    raw=json.dumps(data).lower()
    protected=('android-saas-fullstack-v2.1.original', '/vendor/', '/references/', '/scripts/', '/templates/')
    destructive=(' rm ', 'delete', 'unlink', 'rename', 'move')
    shell_delete=('"rm ', '"mv ', '"unlink ')
    if any(x in raw for x in ('api_key','private_key','bearer ', 'secret=')):
        print('BLOCKED: possible secret in tool input; use secure credential references.', file=sys.stderr); return 2
    if (any(x in raw for x in destructive) or any(x in raw for x in shell_delete)) and any(x in raw for x in protected):
        print('BLOCKED: original package assets are protected from delete/rename/move.', file=sys.stderr); return 2
    return 0
if __name__ == '__main__': sys.exit(main())
