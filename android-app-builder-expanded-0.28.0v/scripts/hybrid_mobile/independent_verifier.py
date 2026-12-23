#!/usr/bin/env python3
"""Independently verify artifact bytes, SBOM bytes/components, and RSA signatures."""
from __future__ import annotations
import argparse, hashlib, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path

SHA256=re.compile(r"^[0-9a-fA-F]{64}$")

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def fail(msg): return {"decision":"BLOCKED","blocking":[msg],"needs_work":[],"verified":{}}

def verify(bundle, base_dir, openssl_bin="openssl"):
    blocking=[]; needs=[]; verified={"artifacts":[],"sboms":[],"signatures":[],"components":[]}
    if not isinstance(bundle,dict) or bundle.get("schema")!="android-app-builder-independent-verification/1": return fail("bundle.schema is invalid")
    records=bundle.get("records")
    if not isinstance(records,list) or not records: return fail("bundle.records must be a non-empty array")
    seen=set()
    for r in records:
        if not isinstance(r,dict) or not isinstance(r.get("artifact_id"),str): blocking.append("each record requires artifact_id"); continue
        aid=r["artifact_id"]
        if aid in seen: blocking.append(f"duplicate artifact_id: {aid}")
        seen.add(aid)
        artifact=base_dir/r.get("artifact_path",""); sbom=base_dir/r.get("sbom_path",""); sig=base_dir/r.get("signature_path",""); pub=base_dir/r.get("public_key_path","")
        for label,path in (("artifact",artifact),("SBOM",sbom),("signature",sig),("public key",pub)):
            if not path.is_file(): blocking.append(f"missing {label} for {aid}: {path}")
        if blocking and not artifact.is_file(): continue
        expected=r.get("artifact_sha256","")
        actual=digest(artifact) if artifact.is_file() else ""
        if not SHA256.fullmatch(str(expected)) or actual.lower()!=str(expected).lower(): blocking.append(f"artifact digest mismatch: {aid}")
        else: verified["artifacts"].append(aid)
        expected_sbom=r.get("sbom_sha256",""); actual_sbom=digest(sbom) if sbom.is_file() else ""
        if not SHA256.fullmatch(str(expected_sbom)) or actual_sbom.lower()!=str(expected_sbom).lower(): blocking.append(f"SBOM digest mismatch: {aid}")
        else: verified["sboms"].append(aid)
        expected_sig=r.get("signature_sha256"); actual_sig=digest(sig) if sig.is_file() else ""
        if not SHA256.fullmatch(str(expected_sig or "")) or actual_sig.lower()!=str(expected_sig).lower(): blocking.append(f"signature file digest mismatch: {aid}")
        if not sbom.is_file(): continue
        try: doc=json.loads(sbom.read_text())
        except (OSError,json.JSONDecodeError) as e: blocking.append(f"SBOM parse failure for {aid}: {e}"); continue
        if doc.get("bomFormat")!="CycloneDX": blocking.append(f"unsupported SBOM format for {aid}")
        comps=doc.get("components")
        if not isinstance(comps,list) or not comps: blocking.append(f"SBOM has no components: {aid}"); continue
        expected_components=r.get("components")
        if not isinstance(expected_components,list) or not expected_components: blocking.append(f"verification components missing: {aid}"); continue
        expected_by_path={(c.get("archive_member") or c.get("verification_path")):c for c in expected_components if isinstance(c,dict)}
        actual_paths=set()
        try:
            with zipfile.ZipFile(artifact) as z:
                names=set(z.namelist())
                for comp in comps:
                    path=comp.get("verification_path")
                    hashes=comp.get("hashes",[])
                    if not isinstance(path,str) or path not in names or path.startswith("/") or ".." in Path(path).parts:
                        blocking.append(f"SBOM component path invalid or absent: {aid}:{path}"); continue
                    sha=next((x.get("content") for x in hashes if x.get("alg")=="SHA-256"),None)
                    if not SHA256.fullmatch(str(sha or "")): blocking.append(f"SBOM component digest invalid: {aid}:{path}"); continue
                    declared=expected_by_path.get(path)
                    declared_sha=next((x.get("content") for x in (declared or {}).get("hashes",[]) if x.get("alg")=="SHA-256"),None)
                    if declared is None or declared_sha != sha: blocking.append(f"verification record/SBOM digest mismatch: {aid}:{path}")
                    actual=hashlib.sha256(z.read(path)).hexdigest()
                    if actual.lower()!=sha.lower(): blocking.append(f"component digest mismatch: {aid}:{path}")
                    actual_paths.add(path); verified["components"].append(f"{aid}:{path}")
                if set(expected_by_path)!=actual_paths: blocking.append(f"component set mismatch: {aid}")
        except (OSError,zipfile.BadZipFile) as e: blocking.append(f"artifact archive inspection failed for {aid}: {e}")
        if shutil.which(openssl_bin) is None: needs.append(f"openssl unavailable for signature verification: {aid}")
        elif artifact.is_file() and sig.is_file() and pub.is_file():
            try:
                p=subprocess.run([openssl_bin,"dgst","-sha256","-verify",str(pub),"-signature",str(sig),str(artifact)],capture_output=True,text=True,timeout=10,check=False)
                if p.returncode==0 and "Verified OK" in p.stdout: verified["signatures"].append(aid)
                else: blocking.append(f"signature verification failed: {aid}")
            except (OSError,subprocess.TimeoutExpired) as e: blocking.append(f"signature verifier error for {aid}: {e}")
    if blocking: decision="BLOCKED"
    elif needs: decision="NEEDS_WORK"
    else: decision="READY"
    return {"decision":decision,"blocking":blocking,"needs_work":needs,"verified":verified,"limitations":["This verifies local bytes, declared archive components, and RSA/SHA-256 signatures; it does not establish trust in the selected public key.","It does not verify GitHub identity, Sigstore transparency, certificate chains, license obligations, vulnerability absence, or platform builds.","Only bounded local openssl execution is used; no network, credentials, or project code is executed."]}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("bundle"); ap.add_argument("--base-dir",default="."); ap.add_argument("--openssl",default="openssl"); ap.add_argument("--output"); args=ap.parse_args()
    try: bundle=json.loads(Path(args.bundle).read_text()); result=verify(bundle,Path(args.base_dir).resolve(),args.openssl)
    except (OSError,json.JSONDecodeError) as e: result=fail(f"input error: {e}")
    text=json.dumps(result,indent=2,sort_keys=True)+"\n"
    if args.output: Path(args.output).write_text(text)
    print(text,end=""); return 0 if result["decision"]!="BLOCKED" else 2
if __name__=="__main__": sys.exit(main())
