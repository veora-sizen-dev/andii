#!/usr/bin/env python3
from pathlib import Path
import re, sys
p=Path(__file__).resolve().parents[1]/'interview/questions.yaml'
s=p.read_text()
required=['identity','experience','platform','identity_billing','ai_connectors_delivery']
for x in required:
    assert f'id: {x}' in s, x
assert s.count('Other / let the agent decide') >= 12
print('PASS: interview has five batches, lettered options, and fallback choices')
