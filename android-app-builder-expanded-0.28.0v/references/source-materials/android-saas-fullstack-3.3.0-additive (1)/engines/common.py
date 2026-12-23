import json, os, platform, subprocess, sys
from pathlib import Path

def load(path):
    p=Path(path); text=p.read_text(encoding='utf-8')
    return json.loads(text) if p.suffix == '.json' else text

def load_json(path):
    """Load JSON with a stable, actionable error message."""
    p=Path(path)
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except FileNotFoundError as exc:
        raise ValueError(f'missing JSON input: {p}') from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f'invalid JSON input {p}: line {exc.lineno} column {exc.colno}') from exc

def dump(path, obj):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(obj, indent=2, sort_keys=True)+'\n', encoding='utf-8')

def run(cmd, cwd=None, timeout=20):
    try:
        r=subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return {'command':cmd,'exit_code':r.returncode,'stdout':r.stdout[-4000:],'stderr':r.stderr[-4000:]}
    except Exception as e: return {'command':cmd,'exit_code':1,'stdout':'','stderr':str(e)}

def package_root(explicit=None):
    return Path(explicit).resolve() if explicit else Path(__file__).resolve().parents[1]

def validate_contract(value, schema_path):
    """Validate the JSON-schema subset used by this package without optional dependencies."""
    schema=json.loads(Path(schema_path).read_text(encoding='utf-8')); errors=[]
    def check(v, s, path='$'):
        typ=s.get('type')
        ok={'object':isinstance(v,dict),'array':isinstance(v,list),'string':isinstance(v,str),
            'number':isinstance(v,(int,float)) and not isinstance(v,bool),
            'integer':isinstance(v,int) and not isinstance(v,bool),'boolean':isinstance(v,bool)}
        if typ in ok and not ok[typ]: errors.append(f'{path}: expected {typ}'); return
        if 'enum' in s and v not in s['enum']: errors.append(f'{path}: expected one of {s["enum"]}')
        if isinstance(v,dict):
            for key in s.get('required',[]):
                if key not in v: errors.append(f'{path}: missing required property {key}')
            for key,child in s.get('properties',{}).items():
                if key in v: check(v[key],child,f'{path}.{key}')
            if s.get('additionalProperties') is False:
                known=set(s.get('properties',{})); errors.extend(f'{path}: unexpected property {key}' for key in v if key not in known)
        if isinstance(v,list) and 'items' in s:
            if 'minItems' in s and len(v) < s['minItems']: errors.append(f'{path}: expected at least {s["minItems"]} items')
            if 'maxItems' in s and len(v) > s['maxItems']: errors.append(f'{path}: expected at most {s["maxItems"]} items')
            for i,item in enumerate(v): check(item,s['items'],f'{path}[{i}]')
    check(value,schema); return errors

def require_contract(value, schema_path):
    errors=validate_contract(value,schema_path)
    if errors: raise ValueError(f"contract violation ({schema_path}): "+'; '.join(errors))
    return value
