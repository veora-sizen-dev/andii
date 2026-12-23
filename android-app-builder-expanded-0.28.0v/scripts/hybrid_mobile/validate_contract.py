#!/usr/bin/env python3
"""Validate hybrid compatibility contracts without building or contacting platforms."""
import json,sys
from pathlib import Path
def main(path):
 d=json.loads(Path(path).read_text()); assert d['schema'].startswith('hybrid-mobile-compatibility/')
 for platform in ('android','ios','shared'): assert platform in d['platforms']
 for name,a in d['adapters'].items(): assert {'android','ios','parity'} <= set(a), name
 print('hybrid contract: PASS')
if __name__=='__main__': main(sys.argv[1])
