#!/usr/bin/env python3
"""Deterministic, read-only SBOM/license/provenance policy evaluator."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

SHA256=re.compile(r"^[0-9a-fA-F]{64}$")
UUID_URN=re.compile(r"^urn:uuid:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
OUTCOMES=("READY", "NEEDS_WORK", "BLOCKED")

def report(decision, project_id, blocking, needs_work, observed):
    return {"decision":decision,"project_id":project_id,"blocking":blocking,"needs_work":needs_work,"observed":observed,"limitations":["An SBOM inventories declared components; it does not prove absence of vulnerabilities.","Provenance and SLSA level claims require independent verification; this evaluator does not verify signatures or attestations.","This gate is read-only and does not inspect artifact bytes, resolve licenses, run builds, or contact networks."]}

def check(bundle, policy):
    blocking=[]; needs=[]; observed={"artifacts":0,"sboms":0,"licenses":[],"slsa_build_levels":[]}
    if not isinstance(bundle,dict) or bundle.get("schema")!="hybrid-mobile-release-evidence/1":
        return report("BLOCKED",None,["bundle.schema must be hybrid-mobile-release-evidence/1"],[],observed)
    if not isinstance(policy,dict) or policy.get("schema")!="android-app-builder-supply-chain-policy/1":
        return report("BLOCKED",bundle.get("project_id"),["policy.schema must be android-app-builder-supply-chain-policy/1"],[],observed)
    allowed=set(policy.get("allowed_sbom_formats",[])); denied=set(policy.get("denied_license_ids",[])); licenses=set(policy.get("allowed_license_ids",[]))
    try: minimum=int(policy.get("min_slsa_build_level",0))
    except (TypeError,ValueError): return report("BLOCKED",bundle.get("project_id"),["min_slsa_build_level must be an integer"],[],observed)
    if minimum<0 or not allowed or not licenses:
        return report("BLOCKED",bundle.get("project_id"),["policy requires non-empty allowed_sbom_formats and allowed_license_ids"],[],observed)
    artifacts=bundle.get("artifacts"); evidence=bundle.get("evidence"); sc=bundle.get("supply_chain")
    if not isinstance(artifacts,list) or not isinstance(evidence,list) or not isinstance(sc,dict):
        return report("BLOCKED",bundle.get("project_id"),["bundle requires artifacts, evidence, and supply_chain arrays/objects"],[],observed)
    artifact_ids=set(); evidence_by_id={}
    for e in evidence:
        if not isinstance(e,dict) or not isinstance(e.get("id"),str): blocking.append("evidence entries require string id")
        elif e["id"] in evidence_by_id: blocking.append(f"duplicate evidence id: {e['id']}")
        else: evidence_by_id[e["id"]]=e
    sboms=sc.get("sboms")
    if not isinstance(sboms,list): return report("BLOCKED",bundle.get("project_id"),blocking+["supply_chain.sboms must be an array"],needs,observed)
    sbom_by_artifact={}
    for sb in sboms:
        if not isinstance(sb,dict) or not isinstance(sb.get("artifact_id"),str): blocking.append("SBOM entries require string artifact_id"); continue
        aid=sb["artifact_id"]
        if aid in sbom_by_artifact: blocking.append(f"duplicate SBOM artifact_id: {aid}")
        sbom_by_artifact[aid]=sb
    for a in artifacts:
        observed["artifacts"]+=1
        if not isinstance(a,dict) or not isinstance(a.get("id"),str): blocking.append("artifact entries require string id"); continue
        aid=a["id"]
        if aid in artifact_ids: blocking.append(f"duplicate artifact id: {aid}")
        artifact_ids.add(aid)
        if not SHA256.fullmatch(str(a.get("sha256",""))): blocking.append(f"invalid artifact sha256: {aid}")
        sb=sbom_by_artifact.get(aid)
        if sb is None: needs.append(f"missing SBOM for artifact: {aid}"); continue
        observed["sboms"]+=1
        fmt=sb.get("format")
        if fmt not in allowed: blocking.append(f"SBOM format not allowed for {aid}: {fmt}")
        if not SHA256.fullmatch(str(sb.get("sha256",""))): blocking.append(f"invalid SBOM sha256: {aid}")
        if policy.get("require_artifact_sbom_digest_match") and sb.get("artifact_sha256")!=a.get("sha256"): blocking.append(f"artifact/SBOM digest mismatch: {aid}")
        serial=sb.get("serial_number")
        if policy.get("require_cyclonedx_serial") and fmt=="cyclonedx-json" and (not isinstance(serial,str) or not UUID_URN.fullmatch(serial)): blocking.append(f"invalid CycloneDX serial number: {aid}")
        ls=sb.get("licenses")
        if not isinstance(ls,list) or not ls: needs.append(f"missing SBOM licenses: {aid}"); continue
        for lic in ls:
            observed["licenses"].append(lic)
            if lic in denied: blocking.append(f"denied license {lic} in {aid}")
            elif lic not in licenses: blocking.append(f"license not on allowlist {lic} in {aid}")
        try: level=int(sb.get("slsa_build_level"))
        except (TypeError,ValueError): blocking.append(f"invalid SLSA build level: {aid}"); level=-1
        observed["slsa_build_levels"].append(level)
        if level<minimum: blocking.append(f"SLSA build level below policy for {aid}: {level} < {minimum}")
        ref=a.get("attestation_evidence_id")
        ev=evidence_by_id.get(ref)
        if not ref or not ev: needs.append(f"missing attestation evidence for {aid}")
        elif ev.get("status")!="passed": blocking.append(f"attestation evidence not passed for {aid}")
    orphan=sorted(set(sbom_by_artifact)-artifact_ids)
    blocking.extend(f"SBOM references unknown artifact: {x}" for x in orphan)
    if blocking: decision="BLOCKED"
    elif needs: decision="NEEDS_WORK"
    else: decision="READY"
    return report(decision,bundle.get("project_id"),blocking,needs,observed)

def main():
    ap=argparse.ArgumentParser(description=__doc__); sub=ap.add_subparsers(dest="cmd",required=True)
    c=sub.add_parser("check"); c.add_argument("bundle"); c.add_argument("policy"); c.add_argument("--output")
    args=ap.parse_args()
    try:
        bundle=json.loads(Path(args.bundle).read_text()); policy=json.loads(Path(args.policy).read_text()); result=check(bundle,policy)
    except (OSError,json.JSONDecodeError) as exc:
        result=report("BLOCKED",None,[f"input error: {exc}"],[],{})
    text=json.dumps(result,indent=2,sort_keys=True)+"\n"
    if args.output: Path(args.output).write_text(text)
    print(text,end="")
    return 0 if result["decision"]!="BLOCKED" else 2
if __name__=="__main__": sys.exit(main())
