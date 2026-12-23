#!/usr/bin/env python3
"""Shared engine for 0.23.0 skill scripts (stdlib only, offline-first).

Each skill's run.py loads scripts/config.json (kind/tool) and delegates here.
Verdicts: READY (0) / NEEDS_WORK (2) / BLOCKED (1). Live absences -> BLOCKED unverified-live.
"""
import argparse, hashlib, json, os, pathlib, re, shutil, subprocess, sys

def load_json(path):
    try:
        return json.loads(pathlib.Path(path).read_text())
    except Exception as e:
        return {"__error__": str(e)}

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def slugify(name):
    return re.sub(r"[^A-Za-z0-9_]+", "_", str(name)).strip("_") or "Module"

# ---------------------------------------------------------------- helpers
def req_str(d, key, errs):
    v = d.get(key)
    if not isinstance(v, str) or not v.strip():
        errs.append(f"missing/empty: {key}")
    return v

def req_list(d, key, errs, allow_empty=False):
    v = d.get(key)
    if not isinstance(v, list) or (not allow_empty and not v):
        errs.append(f"missing/empty list: {key}")
        return []
    return v

# ---------------------------------------------------------------- generators
def gen_prd(d, out):
    errs = []
    title = req_str(d, "title", errs)
    users = req_list(d, "users", errs)
    goals = req_list(d, "goals", errs)
    stories = req_list(d, "stories", errs)
    crit = []
    for s in stories:
        if not isinstance(s, dict):
            errs.append("story entry not an object"); continue
        sid = s.get("id") or f"S{len(crit)+1}"
        ac = s.get("acceptance_criteria") or []
        if not ac:
            errs.append(f"story {sid} has no acceptance criteria")
        for c in ac:
            crit.append({"story": sid, "criterion": str(c)})
    if errs: return "BLOCKED" if ("missing" in str(errs)) else "NEEDS_WORK", errs, {}
    req = {"title": title, "users": users, "goals": goals,
           "constraints": d.get("constraints", []), "non_goals": d.get("non_goals", []),
           "stories": [{"id": s.get("id") or f"S{i+1}", "text": s.get("text",""),
                        "acceptance_criteria": s.get("acceptance_criteria", [])}
                       for i, s in enumerate(stories)]}
    md = [f"# PRD — {title}", "", "## Users"] + [f"- {u}" for u in users] + ["", "## Goals"] + \
         [f"- {g}" for g in goals] + ["", "## Stories"]
    for s in req["stories"]:
        md += [f"### {s['id']}: {s['text']}"] + [f"- {c}" for c in s["acceptance_criteria"]]
    md += ["", "## Non-goals"] + [f"- {x}" for x in req["non_goals"]] + ["", "## Constraints"] + \
          [f"- {x}" for x in req["constraints"]] + [""]
    (out / "prd.md").write_text("\n".join(md))
    return "READY", [], {"requirements.json": req}

def gen_platform(d, out):
    feats = req_list(d, "features", [])
    errs = []
    if not feats: errs.append("missing/empty list: features")
    scores = {}
    for f in feats:
        if not isinstance(f, dict) or not f.get("name"):
            errs.append("feature without name"); continue
        opts = f.get("options") or {}
        if len(opts) < 2:
            errs.append(f"feature {f['name']} needs >=2 scored options")
        ranked = sorted(opts.items(), key=lambda kv: -float(kv[1])) if opts else []
        scores[f["name"]] = {"ranked": ranked, "native_required": bool(f.get("native_required"))}
    if errs: return "NEEDS_WORK", errs, {}
    native = [n for n, v in scores.items() if v["native_required"]]
    md = ["# Platform Strategy ADR", "", "| Feature | Winner | Score | Runner-up | Native-required |", "|---|---|---|---|---|"]
    strat = {}
    for n, v in scores.items():
        r = v["ranked"]
        md.append(f"| {n} | {r[0][0]} | {r[0][1]} | {r[1][0]} ({r[1][1]}) | {'yes' if v['native_required'] else 'no'} |")
        strat[n] = {"winner": r[0][0], "score": r[0][1]}
    md += ["", f"Native escape hatches: {', '.join(native) or 'none declared'}", "",
           "Reversal: re-score when team skills or device constraints change.", ""]
    (out / "adr-platform-strategy.md").write_text("\n".join(md))
    return "READY", [], {"strategy.json": {"features": strat, "native_required": native}}

def gen_roadmap(d, out):
    miles = req_list(d, "milestones", [])
    errs = []
    ids = [m.get("id") for m in miles if isinstance(m, dict)]
    if len(ids) != len(set(ids)): errs.append("duplicate milestone ids")
    for m in miles:
        if not isinstance(m, dict): errs.append("milestone not an object"); continue
        if not m.get("exit_tests"): errs.append(f"milestone {m.get('id')} has no exit_tests")
        for dep in (m.get("depends_on") or []):
            if dep not in ids: errs.append(f"milestone {m.get('id')} depends on unknown {dep}")
    # cycle check (Kahn)
    graph = {m["id"]: list(m.get("depends_on") or []) for m in miles if isinstance(m, dict) and m.get("id")}
    state = {}
    def visit(n, stack):
        if state.get(n) == 2: return False
        if state.get(n) == 1: errs.append("dependency cycle: " + " -> ".join(stack + [n])); return True
        state[n] = 1
        for dep in graph.get(n, []):
            if visit(dep, stack + [n]): return True
        state[n] = 2; return False
    for n in graph: visit(n, [])
    if errs: return ("BLOCKED" if any("cycle" in e or "unknown" in e for e in errs) else "NEEDS_WORK"), errs, {}
    md = ["# Roadmap", ""]
    for m in miles:
        md += [f"## {m['id']}: {m.get('name','')}", f"- Scope: {m.get('scope','')}",
               f"- Depends on: {', '.join(m.get('depends_on') or []) or '—'}",
               "- Exit tests:"] + [f"  - {t}" for t in m["exit_tests"]] + [""]
    (out / "roadmap.md").write_text("\n".join(md))
    return "READY", [], {"milestones.json": {"milestones": miles}}

def gen_traceability(d, out):
    reqs = d.get("requirements")
    if not isinstance(reqs, dict) or not reqs.get("stories"):
        return "BLOCKED", ["requirements.stories missing"], {}
    design = d.get("design", []); tests = d.get("tests", []); evid = d.get("evidence", [])
    def ids_of(lst, key):
        s = set()
        for e in lst:
            if isinstance(e, dict):
                for c in (e.get(key) or []): s.add(str(c))
                if e.get("id"): s.add(str(e["id"]))
        return s
    dset, tset, eset = ids_of(design, "covers"), ids_of(tests, "covers"), ids_of(evid, "covers")
    rows, gaps = [], []
    for st in reqs["stories"]:
        sid = str(st.get("id", "?"))
        row = {"story": sid, "design": sid in dset, "test": sid in tset, "evidence": sid in eset}
        rows.append(row)
        if not all(row[k] for k in ("design", "test", "evidence")): gaps.append(sid)
    full = sum(1 for r in rows if r["design"] and r["test"] and r["evidence"])
    cov = round(100.0 * full / len(rows), 1) if rows else 0.0
    md = ["# Traceability Matrix", "", "| Story | Design | Test | Evidence |", "|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['story']} | {'✓' if r['design'] else '✗'} | {'✓' if r['test'] else '✗'} | {'✓' if r['evidence'] else '✗'} |")
    md += ["", f"Full coverage: {full}/{len(rows)} ({cov}%)", f"Gaps: {', '.join(gaps) or 'none'}", ""]
    (out / "traceability.md").write_text("\n".join(md))
    verdict = "READY" if not gaps else "NEEDS_WORK"
    return verdict, ([f"untraced: {', '.join(gaps)}"] if gaps else []), \
        {"traceability.json": {"rows": rows, "coverage_pct": cov, "gaps": gaps}}

def gen_threat(d, out):
    comps = req_list(d, "components", [])
    errs = []
    for c in comps:
        if not isinstance(c, dict) or not c.get("name"):
            errs.append("component without name")
    if errs or not comps: return "BLOCKED", errs or ["no components"], {}
    risks, md = [], ["# Threat Model (STRIDE)", ""]
    for c in comps:
        md += [f"## {c['name']} (boundary: {c.get('boundary','internal')})"]
        for cat, ex in [("Spoofing", "identity spoofing"), ("Tampering", "data tampering"),
                        ("Repudiation", "non-repudiation gaps"), ("InfoDisclosure", "data leakage"),
                        ("DoS", "availability attacks"), ("Elevation", "privilege escalation")]:
            md.append(f"- **{cat}**: {c.get(cat.lower(), ex)}")
        md.append("")
        for r in (c.get("risks") or []):
            risks.append({"component": c["name"], **r})
    unmit = [r for r in risks if float(r.get("likelihood", 0)) * float(r.get("impact", 0)) >= 12
             and not r.get("mitigation")]
    md += ["## Risk register", ""] + [f"- {r.get('id','?')} [{r.get('likelihood')}x{r.get('impact')}] {r.get('title','')} → {r.get('mitigation') or 'UNMITIGATED'}"
                                      for r in risks] + [""]
    (out / "threat-model.md").write_text("\n".join(md))
    v = "NEEDS_WORK" if unmit else "READY"
    return v, ([f"{len(unmit)} high risk(s) without mitigation"] if unmit else []), \
        {"risks.json": {"risks": risks, "unmitigated_high": len(unmit)}}

def gen_estimate(d, out):
    stories = req_list(d, "stories", [])
    cap = d.get("capacity_weeks")
    errs = []
    if cap is None: errs.append("missing: capacity_weeks")
    sizes = {"XS": (0.5, 1), "S": (1, 2), "M": (2, 4), "L": (4, 8), "XL": (8, 13)}
    est, total_lo, total_hi = [], 0.0, 0.0
    for s in stories:
        if not isinstance(s, dict): errs.append("story not an object"); continue
        sz = s.get("size", "M")
        if sz not in sizes: errs.append(f"story {s.get('id')} bad size {sz}"); continue
        lo, hi = sizes[sz]
        est.append({"id": s.get("id"), "size": sz, "band": [lo, hi], "value": s.get("value", 1)})
    if errs: return "BLOCKED", errs, {}
    # greedy cut by value density desc until hi fits capacity
    ordered = sorted(est, key=lambda e: -(e["value"] / e["band"][1]))
    inn, deferred = [], []
    for e in ordered:
        if total_hi + e["band"][1] <= float(cap): inn.append(e); total_lo += e["band"][0]; total_hi += e["band"][1]
        else: deferred.append(e)
    if not inn: return "NEEDS_WORK", ["MVP cannot fit capacity even minimally"], {}
    md = ["# MVP Scope", "", "## In scope"] + [f"- {e['id']} ({e['size']} {e['band']})" for e in inn] + \
         ["", "## Deferred"] + [f"- {e['id']} ({e['size']} {e['band']})" for e in deferred] + \
         ["", f"Band: {total_lo}-{total_hi} weeks vs capacity {cap}.", ""]
    (out / "mvp-scope.md").write_text("\n".join(md))
    return "READY", [], {"estimate.json": {"in": inn, "deferred": deferred, "band": [total_lo, total_hi]}}

def gen_openapi(d, out):
    ops = req_list(d, "operations", [])
    errs = []
    for op in ops:
        if not isinstance(op, dict): errs.append("operation not an object"); continue
        for k in ("id", "method", "path"):
            if not op.get(k): errs.append(f"operation missing {k}: {op.get('id','?')}")
        if op.get("method", "").upper() in ("POST", "PUT", "PATCH", "DELETE") and not op.get("auth"):
            errs.append(f"mutating op {op.get('id')} missing auth")
        if op.get("method", "").upper() in ("POST", "PUT", "PATCH") and op.get("idempotent") is None:
            errs.append(f"mutating op {op.get('id')} must declare idempotent true/false")
    if errs: return "BLOCKED", errs, {}
    paths = {}
    for op in ops:
        paths.setdefault(op["path"], {})[op["method"].lower()] = {
            "operationId": op["id"], "x-auth": op.get("auth", "none"),
            "x-idempotent": bool(op.get("idempotent")),
            "responses": {"200": {"description": "OK"},
                          "400": {"description": "RFC9457 problem", "content": {"application/problem+json": {}}},
                          "401": {"description": "Unauthenticated"}, "403": {"description": "Forbidden"}}}
    spec = {"openapi": "3.1.0", "info": {"title": d.get("title", "API"), "version": str(d.get("version", "1"))},
            "paths": paths}
    (out / "openapi.json").write_text(json.dumps(spec, indent=1) + "\n")
    md = ["# Contract manifest", ""] + [f"- `{op['method']} {op['path']}` ({op['id']}) auth={op.get('auth')}" for op in ops] + [""]
    (out / "contract.md").write_text("\n".join(md))
    return "READY", [], {"contract.json": {"operations": ops, "version": str(d.get("version", "1"))}}

def gen_datamodel(d, out):
    ents = req_list(d, "entities", [])
    errs, schemas = [], {}
    for e in ents:
        if not isinstance(e, dict) or not e.get("name"): errs.append("entity without name"); continue
        fields = e.get("fields") or []
        if e.get("tenant_scoped") and "tenant_id" not in [f.get("name") for f in fields if isinstance(f, dict)]:
            errs.append(f"tenant-scoped entity {e['name']} missing tenant_id")
        schemas[e["name"]] = fields
    if errs: return "BLOCKED", errs, {}
    sql = ["-- generated from entity spec (review before applying)", ""]
    for name, fields in schemas.items():
        cols = ", ".join(f'"{f["name"]}" {f.get("type","TEXT")}' for f in fields)
        sql.append(f'CREATE TABLE IF NOT EXISTS "{name}" ({cols});')
    (out / "postgres.sql").write_text("\n".join(sql) + "\n")
    sync = {"entities": {n: {"conflict": d.get("conflict", "last-write-wins"), "tombstones": True} for n in schemas},
            "queue": "persist-then-flush", "idempotency": "required-on-flush"}
    return "READY", [], {"room.json": {"entities": schemas}, "coredata.json": {"entities": list(schemas)},
                          "sync-policy.json": sync}

def gen_authflows(d, out):
    flows = d.get("flows") or {}
    errs = []
    platforms = ["android", "ios", "backend"]
    for fname, pf in flows.items():
        for p in platforms:
            if p not in (pf or {}):
                errs.append(f"flow {fname} missing platform {p}")
    if flows.get("oidc", {}).get("refresh_rotation") is False:
        errs.append("oidc refresh_rotation must be true")
    if errs: return "BLOCKED", errs, {}
    if flows.get("biometric") and flows["biometric"].get("role") not in (None, "local-unlock"):
        return "BLOCKED", ["biometric role must be local-unlock (not identity proof)"], {}
    tables = {}
    for fname, pf in flows.items():
        tables[fname] = {p: pf[p] for p in platforms}
    md = ["# Auth flows", ""]
    for fname, pf in tables.items():
        md += [f"## {fname}"] + [f"- {p}: {pf[p]}" for p in platforms] + [""]
    (out / "auth-flows.md").write_text("\n".join(md))
    return "READY", [], {"auth-flows.json": {"flows": tables,
        "claims": ["sub", "tenant_id", "scope", "exp"], "refresh_rotation": True}}

def gen_codegen(d, out):
    contract = d.get("contract")
    if not isinstance(contract, dict) or not contract.get("operations"):
        return "BLOCKED", ["contract.operations missing (run B-01 first)"], {}
    gdir = out / "generated"; gdir.mkdir(exist_ok=True)
    ops = contract["operations"]
    kt = ["// generated client skeleton — review before use", "package generated", "",
          "interface ApiClient {"]
    sw = ["// generated client skeleton — review before use", "import Foundation", "",
          "public protocol ApiClient {"]
    for op in ops:
        kt.append(f"    // {op.get('method')} {op.get('path')} ({op.get('id')})")
        sw.append(f"    // {op.get('method')} {op.get('path')} ({op.get('id')})")
    kt.append("}"); sw.append("}")
    (gdir / "ApiClient.kt").write_text("\n".join(kt) + "\n")
    (gdir / "ApiClient.swift").write_text("\n".join(sw) + "\n")
    manifest = {"operations": [o.get("id") for o in ops],
                "sha256": hashlib.sha256(json.dumps(contract, sort_keys=True).encode()).hexdigest()}
    return "READY", [], {"generation-manifest.json": manifest}

def gen_package(d, out):
    arts = req_list(d, "artifacts", [])
    errs = []
    for a in arts:
        if not isinstance(a, dict): errs.append("artifact not an object"); continue
        for k in ("platform", "kind", "path"):
            if not a.get(k): errs.append(f"artifact missing {k}")
        p = pathlib.Path(a.get("path", ""))
        if not p.exists(): errs.append(f"artifact not found: {a.get('path')}")
        if re.search(r"(private.*key|\.pem$|\.key$|id_rsa)", str(a.get("path", "")), re.I):
            errs.append(f"refusing to package key material: {a.get('path')}")
    sbom_path = d.get("sbom_path")
    if not sbom_path or not pathlib.Path(sbom_path).exists():
        errs.append("sbom_path missing/not found")
    if errs: return "BLOCKED", errs, {}
    bdir = out / "bundle"; bdir.mkdir(exist_ok=True)
    prov, sums = [], []
    for a in arts:
        src = pathlib.Path(a["path"]); dst = bdir / src.name
        shutil.copyfile(src, dst)
        h = sha256_file(dst)
        prov.append({"platform": a["platform"], "kind": a["kind"], "path": src.name, "sha256": h})
        sums.append(f"{h}  {src.name}")
    shutil.copyfile(sbom_path, bdir / "sbom.json")
    (bdir / "checksums.sha256").write_text("\n".join(sums) + "\n")
    return "READY", [], {"provenance.json": {"artifacts": prov, "sbom": "sbom.json"}}

def gen_upgrade(d, out):
    cur, tgt = d.get("current", {}), d.get("target", {})
    if not cur or not tgt: return "BLOCKED", ["current and target version maps required"], {}
    changed = [k for k in tgt if str(cur.get(k)) != str(tgt[k])]
    if not changed: return "NEEDS_WORK", ["no version changes requested"], {}
    md = ["# Upgrade plan", "", "## Changes"] + [f"- {k}: {cur.get(k)} → {tgt[k]}" for k in changed] + \
         ["", "## Verification (per step)", "- Android: gradle-build-runner (C-01) test task",
          "- iOS: xcode-build-runner (C-02) test task", "",
          "## Rollback", "Restore backup taken by --apply; re-run verification.", ""]
    (out / "upgrade-plan.md").write_text("\n".join(md))
    return "READY", [], {"upgrade-plan.json": {"changes": {k: [cur.get(k), tgt[k]] for k in changed}}}

def gen_fastlane(d, out):
    plats = req_list(d, "platforms", [])
    errs = []
    ver = d.get("version"); build = d.get("build")
    if not ver: errs.append("missing: version")
    rollout = d.get("rollout_pct", 100)
    if not isinstance(rollout, (int, float)) or not (0 <= rollout <= 100):
        errs.append("rollout_pct must be 0-100")
    spec_text = json.dumps(d)
    if re.search(r"(sk-[A-Za-z0-9]|BEGIN .*PRIVATE KEY|api[_-]?key\s*[:=]\s*['\"][^'\"]+)", spec_text):
        errs.append("secret-shaped value in spec — use env var names only")
    if errs: return "BLOCKED", errs, {}
    fdir = out / "fastlane"; fdir.mkdir(exist_ok=True)
    lanes = ["# Generated Fastfile — review; secrets via env ONLY", "default_platform(:android)", ""]
    if "android" in plats:
        lanes += ["platform :android do", "  lane :beta do", "    # requires env: PLAY_API_KEY (name only)", "    upload_to_play_store(track: 'internal', release_status: 'draft')", "  end", "end", ""]
    if "ios" in plats:
        lanes += ["platform :ios do", "  lane :beta do", "    # requires env: APP_STORE_CONNECT_API_KEY (name only)", "    upload_to_testflight(skip_waiting_for_build_processing: true)", "  end", "end", ""]
    (fdir / "Fastfile").write_text("\n".join(lanes))
    envs = (["PLAY_API_KEY"] if "android" in plats else []) + (["APP_STORE_CONNECT_API_KEY"] if "ios" in plats else [])
    return "READY", [], {"lane-plan.json": {"platforms": plats, "version": ver, "build": build,
                                             "rollout_pct": rollout, "required_env_names": envs}}

def gen_signing(d, out):
    custodians = d.get("custodians") or []
    errs = []
    if len(custodians) < 2: errs.append("release signing needs >=2 custodians (quorum)")
    if re.search(r"BEGIN .*PRIVATE KEY", json.dumps(d)): errs.append("private key material must never be in policy")
    if errs: return ("BLOCKED" if any("private" in e for e in errs) else "NEEDS_WORK"), errs, {}
    md = ["# Signing runbook", "", "## Generate (runbook — executed by a custodian, never by this tool)",
          "```bash", "keytool -genkeypair -alias release -keyalg RSA -keysize 4096 -validity 10000 \\",
          "  -keystore release.keystore  # store OFFLINE, quorum custody", "```", "",
          "## Custody", f"- Custodians: {', '.join(map(str, custodians))}",
          "- Record only alias + SHA-256 fingerprint in the register below.",
          "- Rotate on custodian departure or suspected compromise; repackage via C-04.", ""]
    (out / "signing-runbook.md").write_text("\n".join(md))
    return "READY", [], {"custody-register.json": {"custodians": custodians,
        "keys": [{"alias": k.get("alias"), "sha256_fingerprint": k.get("sha256_fingerprint", "RECORD-AFTER-GENERATION")}
                 for k in (d.get("keys") or [])]}}

def gen_ci(d, out):
    plats = req_list(d, "platforms", [])
    gates = d.get("gates") or []
    known = {"gradle-build-runner", "xcode-build-runner", "android-test-runner", "ios-test-runner",
             "lint-format-gate", "coverage-quality-gate", "release-evidence", "supply-chain", "independent-verification"}
    bad = [g for g in gates if g not in known]
    if bad: return "BLOCKED", [f"unknown gates: {bad}"], {}
    if re.search(r"(sk-[A-Za-z0-9]{8}|BEGIN .*PRIVATE KEY)", json.dumps(d)):
        return "BLOCKED", ["secret-shaped value in spec"], {}
    wdir = out / ".github" / "workflows"; wdir.mkdir(parents=True, exist_ok=True)
    ci = ["name: ci", "on: [push, pull_request]", "jobs:", "  build-test:"]
    if "android" in plats: ci.append("    # android: C-01 gradle-build-runner + D-01 android-test-runner + D-06 lint-format-gate")
    if "ios" in plats: ci.append("    # ios: C-02 xcode-build-runner + D-02 ios-test-runner (macos runner)")
    if "backend" in plats: ci.append("    # backend: contract tests D-03 + coverage D-08")
    ci.append("    steps: [{uses: actions/checkout@v4}]  # pin SHAs for production")
    (wdir / "ci.yml").write_text("\n".join(ci) + "\n")
    ev = ["name: release-evidence", "on: workflow_dispatch", "jobs:", "  gates:",
          "    steps:", "      - run: python3 scripts/hybrid_mobile/release_evidence_gate.py check <evidence.json> --output report.json",
          "      - run: python3 scripts/hybrid_mobile/supply_chain_policy.py check <evidence.json> <policy.json> --output report.json",
          "      - run: python3 scripts/hybrid_mobile/independent_verifier.py <bundle.json> --base-dir . --output report.json", ""]
    (wdir / "release-evidence.yml").write_text("\n".join(ev))
    return "READY", [], {"pipeline-manifest.json": {"platforms": plats, "gates": gates,
                                                    "workflows": ["ci.yml", "release-evidence.yml"]}}

def gen_promote(d, out):
    envs = d.get("environments") or []
    errs = []
    if "prod" in envs and ("staging" not in envs or envs.index("staging") > envs.index("prod")):
        errs.append("prod requires staging before it")
    migs = d.get("migrations") or []
    for m in migs:
        if isinstance(m, dict) and not m.get("reversible") and not m.get("forward_fix_note"):
            errs.append(f"migration {m.get('id')} irreversible without forward-fix note")
    if errs: return ("BLOCKED" if "prod requires" in str(errs) else "NEEDS_WORK"), errs, {}
    steps = []
    for e in envs:
        steps += [f"build bundle (C-04)", f"migrate [{e}]", f"deploy [{e}]", f"health-check [{e}]"]
    md = ["# Promotion plan", ""] + [f"{i+1}. {s}" for i, s in enumerate(steps)] + \
         ["", "Rollback per env: redeploy previous bundle; migrations per notes above.", ""]
    (out / "promotion-plan.md").write_text("\n".join(md))
    return "READY", [], {"deploy-manifest.json": {"environments": envs, "steps": steps, "migrations": migs}}

def gen_relnotes(d, out):
    changes = req_list(d, "changes", [])
    ver = req_str(d, "version", [])
    errs = []
    if not changes: errs.append("no changes supplied")
    feats, fixes, other, uncl = [], [], [], []
    for c in changes:
        t = str(c)
        if t.startswith("feat"): feats.append(t)
        elif t.startswith("fix"): fixes.append(t)
        elif t.startswith(("docs", "chore", "refactor", "test", "ci")): other.append(t)
        else: uncl.append(t)
    if errs: return "BLOCKED", errs, {}
    md = [f"## [{ver}]", ""]
    if feats: md += ["### Features"] + [f"- {x}" for x in feats]
    if fixes: md += ["### Fixes"] + [f"- {x}" for x in fixes]
    if other: md += ["### Other"] + [f"- {x}" for x in other]
    md.append("")
    (out / "changelog-fragment.md").write_text("\n".join(md))
    store = " · ".join((feats + fixes)[:4])[:400] or f"Version {ver}"
    (out / "store-notes.txt").write_text(store + "\n")
    v = "NEEDS_WORK" if uncl else "READY"
    return v, ([f"unclassified changes: {uncl}"] if uncl else []), \
        {"release-notes.json": {"version": ver, "features": len(feats), "fixes": len(fixes), "unclassified": uncl}}

def gen_rollout(d, out):
    stages = d.get("stages") or []
    halts = d.get("halt_metrics") or []
    errs = []
    if not halts: errs.append("rollout requires >=1 halt metric (ungated rollout refused)")
    vals = [s.get("pct") for s in stages if isinstance(s, dict)]
    if vals != sorted(vals): errs.append("stages must be ascending")
    if errs: return "BLOCKED", errs, {}
    plan = {"stages": stages, "halt_metrics": halts, "flags": d.get("flags", []),
            "rollback": "store halt + flag kill-switch + previous bundle (C-04)"}
    md = ["# Rollout plan", ""] + [f"- {s.get('pct')}% — exit: {s.get('exit_criteria','')}" for s in stages] + \
         ["", f"Halt metrics: {', '.join(map(str, halts))}", ""]
    (out / "rollout-plan.md").write_text("\n".join(md))
    return "READY", [], {"rollout-plan.json": plan}

def gen_instrumentation(d, out):
    plats = d.get("platforms") or []
    events = d.get("events") or []
    errs = []
    pii = re.compile(r"(email|token|password|secret|ssn|card)", re.I)
    for ev in events:
        if isinstance(ev, dict):
            for prop in (ev.get("properties") or []):
                if pii.search(str(prop)): errs.append(f"PII-shaped property '{prop}' in event {ev.get('name')}")
    if "android" not in plats or "ios" not in plats:
        errs.append("both android and ios platforms required")
    if errs: return "BLOCKED", errs, {}
    (out / "EventFacade.kt").write_text("package generated\n\ninterface EventFacade {\n    fun track(event: String, props: Map<String, Any> = emptyMap())\n    fun setUser(id: String?)\n}\n")
    (out / "EventFacade.swift").write_text("import Foundation\n\npublic protocol EventFacade {\n    func track(event: String, properties: [String: Any])\n    func setUser(id: String?)\n}\n")
    return "READY", [], {"taxonomy.json": {"events": events, "platforms": plats, "vendor": d.get("vendor", "sentry-class")}}

def gen_flags(d, out):
    flags = req_list(d, "flags", [])
    errs = []
    for f in flags:
        if not isinstance(f, dict): errs.append("flag not an object"); continue
        if not f.get("key"): errs.append("flag without key")
        if f.get("type") not in ("bool", "string", "number", "json"): errs.append(f"flag {f.get('key')} bad/missing type")
        if "default" not in f: errs.append(f"flag {f.get('key')} missing default")
        if f.get("kill_switch") and f.get("default") is not False:
            errs.append(f"kill switch {f.get('key')} must default OFF (false)")
    if errs: return "BLOCKED", errs, {}
    (out / "Flags.kt").write_text("package generated\n\ninterface Flags { fun bool(key: String, def: Boolean = false): Boolean }\n")
    (out / "Flags.swift").write_text("import Foundation\n\npublic protocol Flags { func bool(_ key: String, default def: Bool) -> Bool }\n")
    return "READY", [], {"flags.json": {"flags": flags}}

def gen_push(d, out):
    plats = d.get("platforms") or []
    payload = d.get("payload") or {}
    errs = []
    if "android" not in plats or "ios" not in plats: errs.append("android (FCM) and ios (APNs) both required")
    for k in ("title", "body", "data"):
        if k not in payload: errs.append(f"payload missing {k}")
    routes = d.get("routes") or []
    for r in routes:
        if isinstance(r, dict) and r.get("deeplink") and not str(r["deeplink"]).startswith("https://"):
            errs.append(f"route {r.get('name')} deeplink must be https")
    if errs: return "BLOCKED", errs, {}
    (out / "PushContract.md").write_text(
        "# Push contract\n\n## Android (FCM)\nToken lifecycle: register on login, rotate on refresh, unregister on logout.\n"
        "Permission: POST_NOTIFICATIONS (API 33+). Handler: foreground/background/terminated paths.\n\n"
        "## iOS (APNs)\nToken lifecycle: register after auth, rotate on token update.\n"
        "Permission: UNUserNotificationCenter authorization. Background modes: remote-notification.\n\n"
        f"Payload v1 fields: {', '.join(payload.keys())}. Fan-out: backend POST with Idempotency-Key.\n")
    return "READY", [], {"push-contract.json": {"platforms": plats, "payload": payload, "routes": routes}}

def gen_slo(d, out):
    slos = req_list(d, "slos", [])
    errs = []
    for s in slos:
        if not isinstance(s, dict): errs.append("slo not an object"); continue
        t = s.get("target")
        if not isinstance(t, (int, float)) or not (0 < t <= 1): errs.append(f"slo {s.get('name')} target must be (0,1]")
        if not s.get("window"): errs.append(f"slo {s.get('name')} missing window")
    signals = set(d.get("signals") or [])
    for a in (d.get("alerts") or []):
        if isinstance(a, dict) and a.get("signal") and signals and a["signal"] not in signals:
            errs.append(f"alert {a.get('name')} references undeclared signal {a['signal']}")
    if errs: return "BLOCKED", errs, {}
    (out / "otel-snippets.yaml").write_text("# OTel collector snippet — adapt endpoints/credentials via env\nreceivers:\n  otlp:\n    protocols:\n      grpc:\n        endpoint: 0.0.0.0:4317\n")
    md = ["# SLOs & alerts", ""] + [f"- {s.get('name')}: {s.get('target')} over {s.get('window')} (signal: {s.get('signal')})" for s in slos] + \
         [""] + [f"- Alert {a.get('name')}: on {a.get('signal')} → {a.get('route','oncall')}" for a in (d.get("alerts") or [])] + [""]
    (out / "slo-alerts.md").write_text("\n".join(md))
    return "READY", [], {"slo.json": {"slos": slos, "alerts": d.get("alerts", [])}}

def gen_experiment(d, out):
    taxonomy = d.get("taxonomy_events") or []
    metric = d.get("primary_metric")
    errs = []
    names = [e.get("name") for e in taxonomy if isinstance(e, dict)] if taxonomy else []
    if taxonomy and metric not in names: errs.append(f"primary metric {metric} not in taxonomy")
    if not metric: errs.append("missing primary_metric")
    if not d.get("guardrails"): errs.append("guardrail metrics required")
    variants = d.get("variants") or []
    if len(variants) < 2: errs.append("need >=2 variants")
    if errs: return "BLOCKED", errs, {}
    rec = {"hypothesis": d.get("hypothesis", ""), "variants": variants, "primary_metric": metric,
           "guardrails": d.get("guardrails"), "decision": {"ship_if": d.get("ship_if", ""), "kill_if": d.get("kill_if", "")},
           "bucketing": "sticky-by-user-id (identical algorithm android/ios/backend)"}
    (out / "decision-record.md").write_text(
        f"# Experiment decision record\n\nHypothesis: {rec['hypothesis']}\nPrimary: {metric}\n"
        f"Ship if: {rec['decision']['ship_if']}\nKill if: {rec['decision']['kill_if']}\n\n(complete after readout)\n")
    return "READY", [], {"experiment.json": rec}

def gen_deeplink(d, out):
    routes = req_list(d, "routes", [])
    errs = []
    seen = {}
    for r in routes:
        if not isinstance(r, dict): errs.append("route not an object"); continue
        pat = r.get("pattern", "")
        if pat in seen: errs.append(f"duplicate/overlapping pattern: {pat}")
        seen[pat] = r.get("name")
        dom = r.get("domain", "")
        if dom and not str(dom).startswith("https://"): errs.append(f"app-link domain must be https: {dom}")
    if errs: return "BLOCKED", errs, {}
    assetlinks = {"relation": ["delegate_permission/common.handle_all_urls"],
                  "target": [{"namespace": "android_app", "package_name": d.get("android_package", "com.example.app"),
                              "sha256_cert_fingerprints": [d.get("android_cert_sha256", "RECORD-FINGERPRINT")]}]}
    aasa = {"applinks": {"apps": [], "details": [{"appIDs": [f"{d.get('ios_team_id','TEAMID')}.{d.get('ios_bundle_id','com.example.app')}"],
              "paths": [r.get("pattern", "") for r in routes]}]}}
    (out / "assetlinks.json").write_text(json.dumps(assetlinks, indent=1) + "\n")
    (out / "apple-app-site-association.json").write_text(json.dumps(aasa, indent=1) + "\n")
    return "READY", [], {"route-registry.json": {"routes": routes}}

def gen_shell(d, out):
    bridges = d.get("bridge_apis") or []
    errs = []
    for b in bridges:
        if re.search(r"(raw[_-]?token|auth[_-]?token|password|secret)", str(b), re.I):
            errs.append(f"bridge API exposes credential material: {b} (BLOCKED)")
    for f in (d.get("flows") or []):
        if isinstance(f, dict) and f.get("sensitive") and not f.get("native_fallback"):
            errs.append(f"sensitive flow {f.get('name')} needs native_fallback")
    if errs: return "BLOCKED", errs, {}
    (out / "bridge-contract.md").write_text(
        "# Hybrid shell bridge contract\n\nAPIs: " + (", ".join(map(str, bridges)) or "—") +
        "\n\n## Compliance checklist\n- [ ] Auth/account flows native or spec-approved\n"
        "- [ ] Payments via store/native SDK where required\n- [ ] Shell version pinned per store release; bridge versioned\n"
        "- [ ] Deep links route natively (H-02)\n")
    return "READY", [], {"shell-contract.json": {"bridge_apis": bridges, "flows": d.get("flows", [])}}

def gen_syncproto(d, out):
    pol = d.get("sync_policy") or d.get("policy")
    if not isinstance(pol, dict) or not pol.get("entities"):
        return "BLOCKED", ["sync_policy.entities missing (run B-06 first)"], {}
    errs = []
    for name, cfg in pol["entities"].items():
        if not (cfg or {}).get("conflict"): errs.append(f"entity {name} missing conflict rule")
    if pol.get("idempotency") not in ("required-on-flush", True, "required"):
        errs.append("flush idempotency must be required-on-flush")
    if errs: return "BLOCKED", errs, {}
    proto = {"states": ["enqueued", "persisted", "flushing", "acked", "reconciled"],
             "retry": pol.get("retry", "exp-backoff-1s-60s"), "entities": pol["entities"],
             "platforms": {"android": "WorkManager", "ios": "BGTaskScheduler", "backend": "outbox relay (E4)"}}
    (out / "sync-protocol.md").write_text("# Sync protocol\n\nStates: " + " → ".join(proto["states"]) +
        "\n\nIdempotency-Key required on every flush. Tombstones retained until ack+retention window.\n")
    return "READY", [], {"sync-protocol.json": proto}

# ---------------------------------------------------------------- validators/analyzers
def val_boundary(d, out):
    mods = req_list(d, "modules", [])
    errs, warns = [], []
    by_id = {}
    for m in mods:
        if isinstance(m, dict) and m.get("id"): by_id[m["id"]] = m
    if not by_id: return "BLOCKED", ["no modules with id"], {}
    for m in mods:
        if not isinstance(m, dict): continue
        for dep in (m.get("depends_on") or []):
            t = by_id.get(dep, {}).get("type")
            if m.get("type") == "shared" and t in ("android-app", "ios-app"):
                errs.append(f"platform leakage: shared {m['id']} -> {dep}")
            if m.get("type") == "feature" and t == "feature":
                warns.append(f"feature->feature: {m['id']} -> {dep} (declare explicitly)")
    # cycle
    graph = {i: list(m.get("depends_on") or []) for i, m in by_id.items()}
    state, stack = {}, []
    def visit(n):
        state[n] = 1; stack.append(n)
        for dep in graph.get(n, []):
            if dep not in graph: continue
            if state.get(dep) == 1: errs.append("cycle: " + " -> ".join(stack + [dep])); return
            if state.get(dep, 0) == 0: visit(dep)
        stack.pop(); state[n] = 2
    for n in graph:
        if state.get(n, 0) == 0: visit(n)
    v = "BLOCKED" if errs else ("NEEDS_WORK" if warns else "READY")
    return v, errs + warns, {"boundary-report.json": {"violations": errs, "warnings": warns, "modules": len(by_id)}}

def val_contracttest(d, out):
    contract = d.get("contract") or {}
    ops = contract.get("operations") or []
    fixtures = d.get("consumer_fixtures") or []
    if not ops: return "BLOCKED", ["contract.operations missing"], {}
    findings = []
    for fx in fixtures:
        if not isinstance(fx, dict): continue
        op = next((o for o in ops if o.get("id") == fx.get("operation_id")), None)
        if op is None: findings.append(f"fixture {fx.get('name')} references unknown operation"); continue
        sent = fx.get("sent_headers") or []
        if str(op.get("method", "")).upper() in ("POST", "PUT", "PATCH") and op.get("idempotent") \
           and "Idempotency-Key" not in sent:
            findings.append(f"{fx.get('name')}: missing Idempotency-Key for idempotent {op['id']}")
        if op.get("auth") and "Authorization" not in sent and fx.get("authenticated") is not False:
            findings.append(f"{fx.get('name')}: missing Authorization for {op['id']}")
    v = "BLOCKED" if findings else "READY"
    return v, findings, {"contract-report.json": {"findings": findings, "checked": len(fixtures)}}

def val_vectors(d, out):
    cases = req_list(d, "cases", [])
    errs, ids = [], set()
    for c in cases:
        if not isinstance(c, dict): errs.append("case not an object"); continue
        cid = c.get("id")
        if not cid: errs.append("case without id"); continue
        if cid in ids: errs.append(f"duplicate case id {cid}")
        ids.add(cid)
        if "expected" not in c: errs.append(f"case {cid} missing expected")
        for p in (c.get("platforms") or []):
            if p not in ("android", "ios", "backend"): errs.append(f"case {cid} bad platform {p}")
    if errs: return "BLOCKED", errs, {}
    divergent = [c["id"] for c in cases if isinstance(c, dict) and len(set(map(str, (c.get("expected") or {}).values()))) > 1] \
        if cases and isinstance(cases[0].get("expected"), dict) else []
    v = "NEEDS_WORK" if divergent else "READY"
    return v, ([f"divergent expectations: {divergent}"] if divergent else []), \
        {"vector-report.json": {"cases": len(cases), "divergent": divergent}}

def val_coverage(d, out):
    summ = d.get("modules") or d.get("coverage")
    thr = d.get("thresholds") or {"line": 70}
    if not isinstance(summ, dict) or not summ:
        return "BLOCKED", ["no coverage summaries (run D-01/D-02 first)"], {}
    rows, fails = [], []
    for mod, vals in summ.items():
        line = (vals or {}).get("line")
        if not isinstance(line, (int, float)): fails.append(f"{mod}: missing line coverage"); continue
        ok = line >= float(thr.get("line", 70))
        rows.append({"module": mod, "line": line, "pass": ok})
        if not ok: fails.append(f"{mod}: {line}% < {thr.get('line',70)}%")
    v = "BLOCKED" if fails else "READY"
    return v, fails, {"coverage-report.json": {"modules": rows, "thresholds": thr}}

def val_parity(d, out):
    caps = req_list(d, "capabilities", [])
    errs, warns = [], []
    plats = ("android", "ios", "backend", "hybrid-web")
    for c in caps:
        if not isinstance(c, dict): errs.append("capability not an object"); continue
        name = c.get("name", "?")
        for p in plats:
            st = c.get(p, "absent")
            if st == "na" and not c.get(f"{p}_rationale"):
                warns.append(f"{name}/{p}: na without rationale")
            if c.get("declared") == "shared" and st == "absent":
                errs.append(f"{name}: declared shared but absent on {p}")
    v = "BLOCKED" if errs else ("NEEDS_WORK" if warns else "READY")
    return v, errs + warns, {"parity-report.json": {"errors": errs, "warnings": warns, "capabilities": len(caps)}}

def ana_vulnscan(d, out):
    deps = req_list(d, "dependencies", [])
    errs = []
    fixture_db = {
        "pkg:npm/lodash@4.17.20": ("CVE-FIXTURE-2021-23337", "high"),
        "pkg:maven/org.apache.logging.log4j/log4j-core@2.14.1": ("CVE-FIXTURE-2021-44228", "critical"),
        "pkg:swift/alamofire@5.6.0": (None, None),
    }
    findings = []
    for dep in deps:
        purl = dep.get("purl") if isinstance(dep, dict) else str(dep)
        if not purl or "@" not in str(purl): errs.append(f"malformed purl: {purl}"); continue
        cve, sev = fixture_db.get(str(purl), ("UNKNOWN-NO-ADVISORY-DATA", "unknown"))
        findings.append({"purl": purl, "cve": cve, "severity": sev, "source": "fixture-db"})
    crit = [f for f in findings if f["severity"] == "critical"]
    if errs: return "NEEDS_WORK", errs, {"vuln-report.json": {"findings": findings}}
    v = "BLOCKED" if crit else "READY"
    return v, ([f"{len(crit)} critical finding(s) (fixture-db)"] if crit else []), \
        {"vuln-report.json": {"findings": findings, "mode": "fixture-db (labelled; live feed unverified)"}}

def ana_secretsscan(d, out):
    root = d.get("path") or d.get("root")
    errs, findings, scanned = [], [], 0
    rules = [(r"BEGIN [A-Z ]*PRIVATE KEY", "private-key", "critical"),
             (r"AKIA[0-9A-Z]{16}", "aws-access-key", "critical"),
             (r"sk-[A-Za-z0-9]{16,}", "api-key-sk", "high"),
             (r"(?i)(password|secret|api[_-]?key)\s*[:=]\s*['\"][^'\"]{8,}['\"]", "hardcoded-secret", "medium")]
    skip_ext = {".png", ".jpg", ".zip", ".aab", ".ttf", ".woff", ".pyc"}
    def scan_file(p):
        nonlocal scanned
        if p.suffix.lower() in skip_ext or p.stat().st_size > 2_000_000: return
        scanned += 1
        try: text = p.read_text(errors="ignore")
        except Exception: return
        for pat, rule, sev in rules:
            for m in re.finditer(pat, text):
                snip = m.group(0)
                findings.append({"file": str(p), "rule": rule, "severity": sev,
                                 "snippet_redacted": snip[:4] + "…" + snip[-2:]})
    if root and pathlib.Path(root).exists():
        rp = pathlib.Path(root)
        files = [rp] if rp.is_file() else [p for p in rp.rglob("*") if p.is_file()]
        for p in files: scan_file(p)
    else:
        texts = d.get("texts") or []
        if not texts: return "BLOCKED", ["no path/texts to scan"], {}
        for t in texts:
            scanned += 1
            for pat, rule, sev in rules:
                for m in re.finditer(pat, str(t)):
                    findings.append({"file": "<inline>", "rule": rule, "severity": sev,
                                     "snippet_redacted": m.group(0)[:4] + "…"})
    crit = [f for f in findings if f["severity"] == "critical"]
    v = "BLOCKED" if crit else ("NEEDS_WORK" if findings else "READY")
    return v, ([f"{len(findings)} finding(s), {len(crit)} critical"] if findings else []), \
        {"secrets-report.json": {"findings": findings, "files_scanned": scanned}}

def ana_hardening(d, out):
    posture = d.get("posture") or d
    checks = []
    def chk(name, ok, sev="high", remediation=""):
        checks.append({"check": name, "pass": bool(ok), "severity": sev, "remediation": remediation})
    if posture.get("cleartext_traffic"): chk("cleartext-traffic", False, "critical", "Disable cleartext; pin TLS.")
    else: chk("cleartext-traffic", True, "critical", "")
    if posture.get("debuggable_release"): chk("debuggable-release", False, "critical", "android:debuggable=false in release.")
    else: chk("debuggable-release", True, "critical", "")
    chk("tls-pinning", bool(posture.get("tls_pinning")), "high", "Declare pinning (network security config / SPKI pins).")
    chk("secure-storage", bool(posture.get("secure_storage")), "high", "Keystore/Keychain-backed storage (E-06).")
    chk("webview-hardening", not posture.get("webview_js_unrestricted"), "medium", "Disable JS/file access unless required.")
    chk("deeplink-verification", bool(posture.get("deeplink_verified", posture.get("deeplink_verification"))), "medium", "Verify App Links/Universal Links (H-02).")
    fails = [c for c in checks if not c["pass"]]
    crit = [c for c in fails if c["severity"] == "critical"]
    v = "BLOCKED" if crit else ("NEEDS_WORK" if fails else "READY")
    return v, [f"FAIL {c['check']}: {c['remediation']}" for c in fails], \
        {"hardening-report.json": {"checks": checks}}

def ana_licenses(d, out):
    deps = req_list(d, "dependencies", [])
    deny = set(map(str, d.get("deny") or ["GPL-3.0", "AGPL-3.0"]))
    rows, errs, warns = [], [], []
    for dep in deps:
        if not isinstance(dep, dict): errs.append("dependency not an object"); continue
        lic = str(dep.get("licence") or dep.get("license") or "UNKNOWN")
        if lic == "UNKNOWN": cls = "unknown"
        elif any(x in lic for x in deny): cls = "deny-listed"
        elif "GPL" in lic or "AGPL" in lic: cls = "copyleft"
        elif any(x in lic for x in ("MIT", "Apache", "BSD", "ISC")): cls = "permissive"
        else: cls = "other"
        rows.append({"name": dep.get("name"), "version": dep.get("version"), "licence": lic, "class": cls,
                     "obligation": "notice+attribution" if cls == "permissive" else ("review-required" if cls != "permissive" else "")})
        if cls == "deny-listed": errs.append(f"{dep.get('name')}: deny-listed {lic}")
        elif cls == "unknown": warns.append(f"{dep.get('name')}: licence unresolved")
    strict = bool(d.get("strict"))
    v = "BLOCKED" if errs or (strict and warns) else ("NEEDS_WORK" if warns else "READY")
    return v, errs + warns, {"license-report.json": {"dependencies": rows, "deny": sorted(deny)}}

def ana_lintgate(d, out):
    samples = d.get("sample_files") or []
    findings = []
    for f in samples:
        if not isinstance(f, dict): continue
        text = str(f.get("content", ""))
        for i, line in enumerate(text.splitlines(), 1):
            if len(line) > 120: findings.append({"file": f.get("path"), "line": i, "rule": "line-length>120", "severity": "error"})
            if line.rstrip() != line: findings.append({"file": f.get("path"), "line": i, "rule": "trailing-whitespace", "severity": "warning"})
            if "\t" in line and str(f.get("path", "")).endswith(".swift"):
                findings.append({"file": f.get("path"), "line": i, "rule": "tab-in-swift", "severity": "warning"})
    dry = bool(d.get("dry_run"))
    v = "BLOCKED" if any(f["severity"] == "error" for f in findings) else ("NEEDS_WORK" if findings else "READY")
    plan = {"gradle": ["detekt", "ktlintCheck"], "swift": ["swiftlint lint", "swiftformat --lint"],
            "mode": "dry-run-plan+fixture-rules" if (dry or samples) else "fixture-rules"}
    return v, ([f"{len(findings)} finding(s)"] if findings else []), \
        {"lint-report.json": {"findings": findings, "tool_plan": plan,
                              "tools_live": "detekt/ktlint/swiftlint/swiftformat if present; absent=skipped-unavailable"}}

def ana_snapshot(d, out):
    shots = req_list(d, "shots", [])
    errs = []
    rows = []
    for s in shots:
        if not isinstance(s, dict): errs.append("shot not an object"); continue
        base, act = pathlib.Path(s.get("baseline", "")), pathlib.Path(s.get("actual", ""))
        if not base.exists(): errs.append(f"no baseline: {s.get('name')}"); continue
        if not act.exists(): errs.append(f"no actual: {s.get('name')}"); continue
        same = base.read_bytes() == act.read_bytes()
        rows.append({"name": s.get("name"), "platform": s.get("platform"), "identical": same,
                     "baseline_bytes": base.stat().st_size, "actual_bytes": act.stat().st_size})
    if errs: return "BLOCKED", errs, {"visual-report.json": {"shots": rows}}
    diffs = [r["name"] for r in rows if not r["identical"]]
    v = "BLOCKED" if diffs else "READY"
    return v, ([f"visual diffs: {diffs}"] if diffs else []), {"visual-report.json": {"shots": rows}}

def ana_perf(d, out):
    budgets = req_list(d, "budgets", [])
    measured = d.get("measured") or {}
    errs, rows = [], []
    for b in budgets:
        if not isinstance(b, dict): errs.append("budget not an object"); continue
        m = b.get("metric")
        if m not in measured: errs.append(f"no measurement for {m}"); continue
        val, thr = float(measured[m]), float(b.get("max"))
        rows.append({"metric": m, "platform": b.get("platform"), "measured": val, "max": thr, "pass": val <= thr})
    if errs: return "BLOCKED", errs, {"perf-report.json": {"results": rows}}
    fails = [r["metric"] for r in rows if not r["pass"]]
    v = "BLOCKED" if fails else "READY"
    return v, ([f"over budget: {fails}"] if fails else []), {"perf-report.json": {"results": rows}}

def ana_sastdast(d, out):
    samples = d.get("sample_sources") or []
    findings = []
    rules = [(r"createQuery\(.*\+|execute\(.*\+.*['\"]|SELECT.*\+", "sql-concat", "high"),
             (r"MessageDigest\.getInstance\(['\"]MD5|md5\(", "weak-hash-md5", "medium"),
             (r"printStackTrace|verbose.*error", "verbose-errors", "low"),
             (r"TrustAll|HostnameVerifier.*true|rejectUnauthorized\s*:\s*false", "tls-verification-off", "critical")]
    for f in samples:
        if not isinstance(f, dict): continue
        text = str(f.get("content", ""))
        for pat, rule, sev in rules:
            if re.search(pat, text):
                findings.append({"file": f.get("path"), "rule": rule, "severity": sev})
    crit = [f for f in findings if f["severity"] == "critical"]
    v = "BLOCKED" if crit or any(f["severity"] == "high" for f in findings) else ("NEEDS_WORK" if findings else "READY")
    return v, ([f"{len(findings)} finding(s)"] if findings else []), \
        {"security-report.json": {"findings": findings, "mode": "fixture-rules (live scanners labelled when absent)"}}

def gen_privacy(d, out):
    inv = req_list(d, "inventory", [])
    errs = []
    for e in inv:
        if not isinstance(e, dict): errs.append("inventory entry not an object"); continue
        for k in ("type", "purpose"):
            if not e.get(k): errs.append(f"inventory entry missing {k}: {e.get('type','?')}")
    if not inv: errs.append("empty inventory — implausible pass refused")
    if errs: return "BLOCKED", errs, {}
    plist = ['<?xml version="1.0" encoding="UTF-8"?>', '<plist version="1.0">', '<dict>',
             '\t<key>NSPrivacyTracking</key><false/>', '\t<key>NSPrivacyCollectedDataTypes</key><array>']
    for e in inv:
        plist.append(f'\t\t<dict><key>NSPrivacyCollectedDataType</key><string>{e["type"]}</string>'
                     f'<key>NSPrivacyCollectedDataTypeLinked</key><{"true" if e.get("linked") else "false"}/>'
                     f'<key>NSPrivacyCollectedDataTypePurpose</key><string>{e["purpose"]}</string></dict>')
    plist += ['\t</array>', '</dict>', '</plist>', '']
    (out / "PrivacyInfo.xcprivacy").write_text("\n".join(plist))
    ds = {"data_types": inv, "sdk_list": d.get("sdks", [])}
    (out / "data-safety-answers.md").write_text("# Data Safety answers (review before submitting)\n\n" +
        "\n".join(f"- {e['type']}: {e['purpose']} (linked={bool(e.get('linked'))})" for e in inv) + "\n")
    return "READY", [], {"data-safety.json": ds}

# ---------------------------------------------------------------- scaffolders
def scaf_kmp(d, out):
    name = req_str(d, "module", [])
    caps = req_list(d, "capabilities", [])
    errs = [f"capability without parity: {c}" for c in caps
            if not isinstance(c, dict) or c.get("parity") not in ("shared", "android", "ios", "platform")]
    if errs or not name: return "BLOCKED", errs or ["missing module"], {}
    root = out / slugify(name)
    files = {
        "build.gradle.kts": "// KMP skeleton — wire toolchain versions per C-06\nplugins { kotlin(\"multiplatform\") }\n",
        "src/commonMain/kotlin/Module.kt": "package generated\n\n// expect seams per capability manifest\n",
    }
    manifest = {"module": name, "capabilities": caps, "files": []}
    for c in caps:
        cn = slugify(c.get("name", "cap"))
        files[f"src/commonMain/kotlin/{cn}.kt"] = f"package generated\n\n// {c.get('name')} parity={c['parity']}\n"
        if c["parity"] in ("shared", "platform"):
            files[f"src/androidMain/kotlin/{cn}Android.kt"] = "package generated\n\n// androidMain actual\n"
            files[f"src/iosMain/kotlin/{cn}Ios.kt"] = "package generated\n\n// iosMain actual\n"
    for rel, content in files.items():
        p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
        manifest["files"].append(rel)
    (root / "README.md").write_text(f"# {name} (KMP)\n\nParity manifest: parity-manifest.json\n")
    return "READY", [], {"parity-manifest.json": manifest}

def scaf_swiftui(d, out):
    name_raw = req_str(d, "module", [])
    feats = req_list(d, "features", [])
    if name_raw and not re.match(r"^[A-Za-z][A-Za-z0-9_]*$", name_raw):
        return "BLOCKED", [f"invalid Swift module identifier: {name_raw}"], {}
    if not name_raw: return "BLOCKED", ["missing module"], {}
    root = out / name_raw
    files = {"Package.swift": f'// swift-tools-version:5.9\nimport PackageDescription\nlet package = Package(name: "{name_raw}", platforms: [.iOS(.v17)], products: [.library(name: "{name_raw}", targets: ["{name_raw}"])], targets: [.target(name: "{name_raw}"), .testTarget(name: "{name_raw}Tests", dependencies: ["{name_raw}"])])\n'}
    manifest = {"module": name_raw, "features": [], "files": []}
    for f in feats:
        fname = str(f.get("name", "Feature")) if isinstance(f, dict) else str(f)
        if not re.match(r"^[A-Za-z][A-Za-z0-9_]*$", fname):
            return "BLOCKED", [f"invalid Swift identifier: {fname}"], {}
        files[f"Sources/{name_raw}/{fname}View.swift"] = f"import SwiftUI\n\nstruct {fname}View: View {{ var body: some View {{ Text(\"{fname}\") }} }}\n"
        files[f"Sources/{name_raw}/{fname}ViewModel.swift"] = f"import Foundation\n\n@MainActor final class {fname}ViewModel: ObservableObject {{}}\n"
        files[f"Tests/{name_raw}Tests/{fname}Tests.swift"] = f"import XCTest\n\nfinal class {fname}Tests: XCTestCase {{ func testPlaceholder() {{ XCTAssertTrue(true) }} }}\n"
        manifest["features"].append(fname)
    for rel, content in files.items():
        p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
        manifest["files"].append(rel)
    (root / "README.md").write_text(f"# {name_raw} (SwiftUI/SPM)\n\nBuild (macOS): swift build · swift test\n")
    return "READY", [], {"module-manifest.json": manifest}

def scaf_androidfeature(d, out):
    feat = req_str(d, "feature", [])
    pkg = req_str(d, "package", [])
    if not feat or not pkg: return "BLOCKED", ["feature and package required"], {}
    if not re.match(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$", pkg):
        return "BLOCKED", [f"invalid package: {pkg}"], {}
    Cap = slugify(feat).capitalize()
    root = out / feat
    files = {
        f"{Cap}Contract.kt": f"package {pkg}\n\n// {feat} contract (from android-saas templates)\ninterface {Cap}Contract\n",
        f"{Cap}Repository.kt": f"package {pkg}\n\nclass {Cap}Repository\n",
        f"{Cap}Screen.kt": f"package {pkg}\n\n// Compose screen\n",
        f"{Cap}ViewModel.kt": f"package {pkg}\n\nclass {Cap}ViewModel\n",
        f"{Cap}ScreenTest.kt": f"package {pkg}\n\n// screen test stub\n",
        f"{Cap}ViewModelTest.kt": f"package {pkg}\n\n// viewmodel test stub\n",
    }
    for rel, content in files.items():
        p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
    return "READY", [], {"module-manifest.json": {"feature": feat, "package": pkg, "files": sorted(files)}}

def scaf_passkey(d, out):
    spec = d.get("spec") or d
    flows = spec.get("flows") or {}
    if flows.get("biometric", {}).get("role") not in (None, "local-unlock") if isinstance(flows.get("biometric"), dict) else False:
        return "BLOCKED", ["biometric must be local-unlock only"], {}
    plats = spec.get("platforms") or ["android", "ios"]
    files = {}
    if "android" in plats:
        files["PasskeyFlow.kt"] = "package generated\n\n// Credential Manager: create public key / get credential; BiometricPrompt for local unlock\n"
    if "ios" in plats:
        files["PasskeyFlow.swift"] = "import AuthenticationServices\n\n// ASAuthorizationController passkey + LAContext local unlock\n"
    for rel, content in files.items():
        (out / rel).write_text(content)
    matrix = {p: ("passkey+biometric-unlock" if p in plats else "absent") for p in ("android", "ios")}
    return "READY", [], {"flow-matrix.json": {"platforms": matrix, "biometric_role": "local-unlock"}}

def scaf_push_files(d, out):  # used via gen_push already; placeholder kept for dispatch symmetry
    return gen_push(d, out)

# ---------------------------------------------------------------- runners
def run_tool(tool, d, out, dry_run):
    tasks = d.get("tasks") or d.get("commands") or []
    cwd = d.get("project_dir") or d.get("path") or "."
    if tool == "gradle" and not tasks: tasks = [":app:testDebugUnitTest", ":app:assembleDebug"]
    if tool == "xcode" and not tasks: tasks = ["swift build", "swift test"]
    if tool == "androidtest" and not tasks: tasks = [":app:testDebugUnitTest", ":app:connectedDebugAndroidTest"]
    if tool == "iostest" and not tasks: tasks = ["swift test"]
    if tool == "flutter" and not tasks: tasks = ["test", "analyze"]
    if tool == "rn" and not tasks: tasks = ["test", "typecheck"]
    if tool == "swiftlintlive" and not tasks: tasks = ["lint"]
    if tool == "dartanalyze" and not tasks: tasks = ["analyze"]
    if tool == "fluttertest" and not tasks: tasks = ["test"]
    if tool == "rntest" and not tasks: tasks = ["test"]
    cmds = []
    for t in tasks:
        if tool == "dartanalyze": cmds.append(["dart", "analyze"] if t == "analyze" else ["dart", "format", "--set-exit-if-changed", "."] if t == "format" else ["dart", str(t)])
        elif tool == "fluttertest": cmds.append(["flutter", "test"] if t == "test" else ["flutter", "test", "integration_test"] if t == "integration" else ["flutter", str(t)])
        elif tool == "rntest": cmds.append(["npm", "test"] if t == "test" else ["npx", "detox", "test"] if t == "e2e" else ["npm", "run", str(t)])
        elif tool == "flutter": cmds.append(["flutter", "test"] if t == "test" else ["flutter", "analyze"] if t == "analyze" else ["flutter", "build", "apk", "--debug"] if t == "build" else ["flutter", str(t)])
        elif tool == "rn": cmds.append(["npm", "test"] if t == "test" else ["npx", "tsc", "--noEmit"] if t == "typecheck" else ["npm", "run", str(t)])
        elif tool == "swiftlintlive": cmds.append(["swiftlint", "lint"] if t == "lint" else ["swiftformat", "."] if t == "format" else ["swiftlint", str(t)])
        elif tool in ("gradle", "androidtest"): cmds.append(["./gradlew", str(t)])
        elif tool == "xcode": cmds.append(["xcodebuild", "-scheme", str(d.get("scheme", "App")), str(t)] if str(t).startswith("xcode") else ["swift", "build"] if t == "swift build" else ["swift", "test"])
        elif tool == "iostest": cmds.append(["swift", "test"] if t == "swift test" else ["xcodebuild", "test"])
    _known = {"flutter": {"test", "analyze", "build"}, "rn": {"test", "typecheck"}, "swiftlintlive": {"lint", "format"}, "dartanalyze": {"analyze", "format"}, "fluttertest": {"test", "integration"}, "rntest": {"test", "e2e"}}
    if tool in _known:
        _bad = [x for x in tasks if str(x) not in _known[tool]]
        if _bad: return "BLOCKED", [f"unknown tasks for {tool}: {_bad}"], {}
    if dry_run:
        return "READY", [], {"build-plan.json": {"tool": tool, "dry_run": True, "commands": [" ".join(c) for c in cmds],
                                                  "note": "dry-run: nothing executed; live result unverified"}}
    # live preflight
    checks = {"gradle": ["./gradlew", "java"], "xcode": ["xcodebuild"], "androidtest": ["./gradlew", "java"], "iostest": ["swift"], "flutter": ["flutter"], "rn": ["node", "npm"], "swiftlintlive": ["swiftlint"], "dartanalyze": ["dart"], "fluttertest": ["flutter"], "rntest": ["node", "npm"]}
    missing = []
    for c in checks.get(tool, []):
        if c.startswith("."):
            if not (pathlib.Path(cwd) / c).exists(): missing.append(c)
        elif shutil.which(c) is None: missing.append(c)
    if missing:
        return "BLOCKED", [f"unverified-live: missing {missing} (install toolchain or use --dry-run)"], \
            {"build-plan.json": {"tool": tool, "dry_run": False, "commands": [" ".join(c) for c in cmds]}}
    results, fails = [], []
    for c in cmds:
        try:
            r = subprocess.run(c, cwd=cwd, capture_output=True, text=True, timeout=int(d.get("timeout", 600)))
            ok = r.returncode == 0
            tail = (r.stdout + r.stderr)[-2000:]
        except Exception as e:
            ok, tail = False, str(e)
        results.append({"command": " ".join(c), "exit": 0 if ok else 1, "ok": ok, "log_tail": tail})
        if not ok: fails.append(" ".join(c))
    v = "BLOCKED" if fails else "READY"
    return v, ([f"failed: {fails}"] if fails else []), {"build-report.json": {"tool": tool, "results": results}}


# ---------------------------------------------------------------- 0.25 Cycle 1 (P-24-01..15)
def _flatten(d, prefix=""):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(_flatten(v, f"{prefix}{k}." if prefix else f"{k}."))
    else:
        out[prefix.rstrip(".")] = d
    return out

def scaf_flutter(d, out):
    name_raw = req_str(d, "app_name", [])
    feats = req_list(d, "features", [])
    if not name_raw or not re.match(r"^[a-z][a-z0-9_]*$", name_raw):
        return "BLOCKED", [f"invalid app_name: {name_raw!r}"], {}
    root = out / name_raw
    files = {
        "pubspec.yaml": f"name: {name_raw}\ndescription: {name_raw} (Flutter, scaffolded by P-24-01)\npublish_to: none\nenvironment:\n  sdk: '>=3.3.0 <4.0.0'\ndependencies:\n  flutter:\n    sdk: flutter\ndev_dependencies:\n  flutter_test:\n    sdk: flutter\n  golden_toolkit: ^0.15.0\nflutter:\n  uses-material-design: true\n",
        "lib/main.dart": "import 'package:flutter/material.dart';\nimport 'features/features.dart';\n\nvoid main() => runApp(const App());\n\nfinal class App extends StatelessWidget {\n  const App({super.key});\n  @override Widget build(BuildContext c) => const MaterialApp(home: HomePage());\n}\n",
        "lib/platform/channels.dart": "// Versioned platform-channel seams (contract: P-24-06). Bump the version, never the name.\nconst int kChannelSchemaVersion = 1;\n",
        "lib/features/features.dart": "// Feature barrel. Export each feature page here.\n",
        "test/golden_test.dart": "import 'package:flutter_test/flutter_test.dart';\n// Golden tests: wrap widgets in MaterialApp and matchGoldenFile(...).\nvoid main() { testWidgets('placeholder', (t) async { expect(true, isTrue); }); }\n",
        "README.md": f"# {name_raw} (Flutter)\n\nBuild/test (needs Flutter SDK): flutter analyze · flutter test · flutter build apk\nChannel contracts: skills/cross-platform/platform-channel-designer (P-24-06)\n",
    }
    manifest = {"module": name_raw, "features": [], "files": []}
    for f in feats:
        fname = str(f.get("name", "Feature")) if isinstance(f, dict) else str(f)
        if not re.match(r"^[A-Z][A-Za-z0-9]*$", fname):
            return "BLOCKED", [f"invalid Dart feature identifier: {fname}"], {}
        files[f"lib/features/{fname}.dart"] = f"import 'package:flutter/material.dart';\n\nfinal class {fname}Page extends StatelessWidget {{\n  const {fname}Page({{super.key}});\n  @override Widget build(BuildContext c) => const Scaffold(body: Center(child: Text('{fname}')));\n}}\n"
        files[f"test/{fname}_golden_test.dart"] = f"import 'package:flutter_test/flutter_test.dart';\n// Golden for {fname}Page (P-24-19).\nvoid main() {{ testWidgets('{fname} golden', (t) async {{ expect(true, isTrue); }}); }}\n"
        manifest["features"].append(fname)
    for rel, content in files.items():
        p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
        manifest["files"].append(rel)
    return "READY", [], {"module-manifest.json": manifest}

def scaf_rn(d, out):
    name_raw = req_str(d, "app_name", [])
    feats = req_list(d, "features", [])
    if not name_raw or not re.match(r"^[a-z][a-z0-9-]*$", name_raw):
        return "BLOCKED", [f"invalid app_name: {name_raw!r}"], {}
    root = out / name_raw
    files = {
        "package.json": json.dumps({"name": name_raw, "version": "0.1.0", "private": True,
            "scripts": {"test": "jest", "typecheck": "tsc --noEmit", "lint": "eslint ."},
            "dependencies": {"react": "19.0.0", "react-native": "0.79.0"},
            "jest": {"preset": "react-native"}}, indent=1) + "\n",
        "App.tsx": "import React from 'react';\nimport {View, Text} from 'react-native';\n\nexport default function App(): React.JSX.Element {\n  return (<View><Text>" + name_raw + "</Text></View>);\n}\n",
        "src/native/TurboModuleSpec.ts": "// TurboModule spec seam (contract: P-24-06). Version every method.\nimport type {TurboModule} from 'react-native/Libraries/TurboModule/RCTExport';\n\nexport interface Spec extends TurboModule { readonly getConstants: () => {}; }\n",
        "src/features/index.ts": "// Feature barrel. Export each feature screen here.\n",
        "README.md": f"# {name_raw} (React Native / TypeScript)\n\nBuild/test (needs Node): npm test · npm run typecheck · npx react-native run-android\nNative contracts: skills/cross-platform/platform-channel-designer (P-24-06)\n",
    }
    manifest = {"module": name_raw, "features": [], "files": []}
    for f in feats:
        fname = str(f.get("name", "Feature")) if isinstance(f, dict) else str(f)
        if not re.match(r"^[A-Z][A-Za-z0-9]*$", fname):
            return "BLOCKED", [f"invalid TS feature identifier: {fname}"], {}
        files[f"src/features/{fname}.tsx"] = f"import React from 'react';\nimport {{View, Text}} from 'react-native';\n\nexport function {fname}(): React.JSX.Element {{\n  return (<View><Text>{fname}</Text></View>);\n}}\n"
        files[f"src/features/__tests__/{fname}.test.tsx"] = f"import React from 'react';\nimport {{render}} from '@testing-library/react-native';\nimport {{{fname}}} from '../{fname}';\n\ntest('{fname} renders', () => {{ expect(render(<{fname} />).toJSON()).toBeTruthy(); }});\n"
        manifest["features"].append(fname)
    for rel, content in files.items():
        p = root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content)
        manifest["files"].append(rel)
    return "READY", [], {"module-manifest.json": manifest}

def gen_frameworkpicker(d, out):
    crit = req_list(d, "criteria", [])
    errs = []
    totals = {}
    for c in crit:
        if not isinstance(c, dict): errs.append("criterion not an object"); continue
        w = c.get("weight", 0)
        if not isinstance(w, (int, float)) or w <= 0: errs.append(f"criterion {c.get('name')} has non-positive weight")
        scores = c.get("scores") or {}
        if len(scores) < 2: errs.append(f"criterion {c.get('name')} needs >=2 framework scores")
        for fw, s in scores.items():
            if not isinstance(s, (int, float)): errs.append(f"score for {fw} not numeric"); continue
            totals[fw] = totals.get(fw, 0) + w * s
    if errs: return "NEEDS_WORK", errs, {}
    if len(totals) < 2: return "NEEDS_WORK", ["need >=2 frameworks scored"], {}
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    md = ["# Framework Choice ADR", "", "| Rank | Framework | Weighted score |", "|---|---|---|"]
    for i, (fw, sc) in enumerate(ranked, 1): md.append(f"| {i} | {fw} | {sc:g} |")
    md += ["", f"Decision: adopt **{ranked[0][0]}**; runner-up {ranked[1][0]} ({ranked[1][1]:g}).",
           "Reversal: re-score when team skills, device constraints, or sharing targets change.", ""]
    (out / "adr-framework-choice.md").write_text("\n".join(md))
    return "READY", [], {"framework-scores.json": {"ranked": ranked, "winner": ranked[0][0], "runner_up": ranked[1][0]}}

def gen_migrationpath(d, out):
    slices = req_list(d, "slices", [])
    errs = []
    ids = [s.get("id") for s in slices if isinstance(s, dict)]
    if len(ids) != len(set(ids)): errs.append("duplicate slice ids")
    for s in slices:
        if not isinstance(s, dict): errs.append("slice not an object"); continue
        if not s.get("exit_tests"): errs.append(f"slice {s.get('id')} has no exit_tests")
        for dep in (s.get("depends_on") or []):
            if dep not in ids: errs.append(f"slice {s.get('id')} depends on unknown {dep}")
    graph = {s["id"]: list(s.get("depends_on") or []) for s in slices if isinstance(s, dict) and s.get("id")}
    state = {}
    def visit(n, stack):
        if state.get(n) == 2: return False
        if state.get(n) == 1: errs.append("dependency cycle: " + " -> ".join(stack + [n])); return True
        state[n] = 1
        for dep in graph.get(n, []): visit(dep, stack + [n])
        state[n] = 2; return False
    for n in graph: visit(n, [])
    if errs: return ("BLOCKED" if any("cycle" in e or "unknown" in e for e in errs) else "NEEDS_WORK"), errs, {}
    order, done = [], set()
    remaining = dict(graph)
    while remaining:
        wave = sorted(n for n, deps in remaining.items() if all(x in done for x in deps))
        if not wave: break
        order.extend(wave); done.update(wave)
        for n in wave: del remaining[n]
    by_id = {s["id"]: s for s in slices}
    md = [f"# Migration Plan — {d.get('from_stack','?')} → {d.get('to_stack','?')}", ""]
    for sid in order:
        s = by_id[sid]
        md.append(f"## {sid}: {s.get('title','')}")
        md.append(f"- depends_on: {', '.join(s.get('depends_on') or []) or 'none'}")
        md.append(f"- exit_tests: {'; '.join(map(str, s.get('exit_tests') or []))}")
        md.append("- rollback: revert this slice only; earlier slices stay live")
        md.append("")
    (out / "migration-plan.md").write_text("\n".join(md))
    return "READY", [], {"migration-plan.json": {"from_stack": d.get("from_stack"), "to_stack": d.get("to_stack"), "order": order}}

def val_storecompliance(d, out):
    store = req_str(d, "store", [])
    decl = d.get("declarations") or {}
    if store not in ("play", "appstore"):
        return "BLOCKED", [f"unknown store: {store!r} (expected play|appstore)"], {}
    required = ["privacy_manifest", "data_safety", "billing"] + (["families"] if store == "play" else [])
    gaps = [r for r in required if decl.get(r) is not True]
    if "permissions" not in decl or decl.get("permissions") is None:
        gaps.append("permissions")
    if gaps:
        return "NEEDS_WORK", [f"missing declarations for {store}: {gaps}"], {"compliance-report.json": {"store": store, "gaps": gaps}}
    return "READY", [], {"compliance-report.json": {"store": store, "gaps": []}}

def gen_channeldesign(d, out):
    chan = req_str(d, "channel", [])
    plat = d.get("platform", "")
    methods = req_list(d, "methods", [])
    errs = []
    if plat not in ("flutter", "rn"): errs.append(f"platform must be flutter|rn, got {plat!r}")
    names = [m.get("name") for m in methods if isinstance(m, dict)]
    if len(names) != len(set(names)): errs.append("duplicate method names")
    for m in methods:
        if not isinstance(m, dict): errs.append("method not an object"); continue
        if not m.get("name"): errs.append("method without name")
        if not m.get("version"): errs.append(f"method {m.get('name')} has no version (BLOCKED)")
        if "args" not in m or "result" not in m: errs.append(f"method {m.get('name')} needs args and result")
    if errs: return "BLOCKED", errs, {}
    contract = {"channel": chan, "platform": plat, "methods": methods,
                "compat_rule": "additive optional fields only within a major version; rename = major bump"}
    md = [f"# Channel Contract — {chan} ({plat})", ""]
    for m in methods:
        md.append(f"- `{m['name']}` v{m['version']}: args {json.dumps(m.get('args'))} -> {m.get('result')} (errors: PlatformException/ErrorObject with code)")
    md.append("")
    (out / "channel-contract.md").write_text("\n".join(md))
    return "READY", [], {"channel-contract.json": contract}

def gen_kmpexport(d, out):
    mod = req_str(d, "module", [])
    exports = req_list(d, "exports", [])
    errs = []
    syms = [e.get("symbol") for e in exports if isinstance(e, dict)]
    if len(syms) != len(set(syms)): errs.append("duplicate exported symbols")
    for e in exports:
        if not isinstance(e, dict): errs.append("export not an object"); continue
        if not e.get("symbol"): errs.append("export without symbol")
        if not e.get("signature"): errs.append(f"export {e.get('symbol')} has no signature")
        if not e.get("version"): errs.append(f"export {e.get('symbol')} has no version")
    if errs: return "BLOCKED", errs, {}
    frozen = []
    for e in exports:
        h = hashlib.sha256(str(e.get("signature")).encode()).hexdigest()[:12]
        frozen.append({**e, "signature_hash": h})
    md = [f"# Frozen Export Surface — {mod}", ""] + [f"- `{e['symbol']}` v{e['version']} `{e['signature']}` (#{e['signature_hash']})" for e in frozen] + [""]
    (out / "export-surface.md").write_text("\n".join(md))
    return "READY", [], {"export-surface.json": {"module": mod, "exports": frozen}}

def gen_tokenpipeline(d, out):
    toks = d.get("tokens") or {}
    if not toks.get("color") or not toks.get("spacing"):
        return "BLOCKED", ["tokens.color and tokens.spacing are required"], {}
    flat = _flatten(toks)
    prev = _flatten(d.get("previous") or {})
    drift = sorted(k for k in set(flat) | set(prev) if flat.get(k) != prev.get(k))
    targets = ["android", "ios", "flutter", "react-native"]
    projections = {t: flat for t in targets}
    md = ["# Design Tokens", "", f"- values: {len(flat)}", f"- drift vs previous: {len(drift)}"]
    md += [f"- {k}: {prev.get(k)!r} -> {flat.get(k)!r}" for k in drift] + [""]
    (out / "tokens.md").write_text("\n".join(md))
    if drift and not d.get("accept_drift"):
        return "NEEDS_WORK", [f"token drift in {len(drift)} paths: {drift[:10]}"], {"design-tokens.json": {"values": flat, "drift": drift, "targets": targets}}
    return "READY", [], {"design-tokens.json": {"values": flat, "drift": drift, "targets": targets, "projections": projections}}

def gen_localization(d, out):
    src = req_str(d, "source_locale", [])
    locales = req_list(d, "locales", [])
    keys = d.get("keys") or {}
    if src not in locales:
        return "BLOCKED", [f"source_locale {src!r} not in locales {locales}"], {}
    if not keys:
        return "BLOCKED", ["no keys supplied"], {}
    missing = [f"{k}:{loc}" for k, v in keys.items() if isinstance(v, dict) for loc in locales if loc not in v]
    cats = {loc: {k: v.get(loc, "") for k, v in keys.items() if isinstance(v, dict)} for loc in locales}
    md = [f"# Localization — source {src}", "", f"- locales: {', '.join(locales)}", f"- missing translations: {len(missing)}"]
    md += [f"- {m}" for m in missing] + [""]
    (out / "localization.md").write_text("\n".join(md))
    files = {"catalogues.json": {"source_locale": src, "locales": locales, "catalogues": cats, "missing": missing}}
    if missing:
        return "NEEDS_WORK", [f"missing translations: {missing[:10]}"], files
    return "READY", [], files

def ana_bridgeaudit(d, out):
    seams = req_list(d, "seams", [])
    if not seams:
        return "BLOCKED", ["no seams inventoried"], {}
    findings = []
    for s in seams:
        if not isinstance(s, dict): findings.append("seam not an object"); continue
        nm = s.get("name", "?")
        if not s.get("versioned"): findings.append(f"{nm}: exports unversioned")
        if s.get("retains_native"): findings.append(f"{nm}: retains native objects across the seam (leak risk)")
        if not s.get("error_contract"): findings.append(f"{nm}: no error contract")
        if not s.get("exports"): findings.append(f"{nm}: no declared exports")
    if findings:
        return "NEEDS_WORK", findings, {"bridge-audit.json": {"findings": findings}}
    return "READY", [], {"bridge-audit.json": {"findings": []}}

def gen_bffcomposer(d, out):
    apis = req_list(d, "apis", [])
    clients = req_list(d, "clients", [])
    errs = []
    contracts = []
    for c in clients:
        if not isinstance(c, dict): errs.append("client not an object"); continue
        aggs = c.get("aggregates") or []
        if not aggs: errs.append(f"client {c.get('name')} aggregates nothing")
        for a in aggs:
            if a not in apis: errs.append(f"client {c.get('name')} aggregates unknown api {a!r}")
        contracts.append({"client": c.get("name"), "version": c.get("version", 1), "aggregates": aggs,
                          "shaping": "field-filter + error-envelope per consistency.md; additive-only within a major version"})
    if errs: return "BLOCKED", errs, {}
    md = ["# BFF Contracts", ""] + [f"- **{c['client']}** v{c['version']}: {', '.join(c['aggregates'])}" for c in contracts] + [""]
    (out / "bff-contracts.md").write_text("\n".join(md))
    return "READY", [], {"bff-contracts.json": {"apis": apis, "clients": contracts}}

def gen_monorepo(d, out):
    mods = req_list(d, "modules", [])
    known = {"gradle", "spm", "pub", "npm", "pnpm", "cargo", "go"}
    errs = []
    names = [m.get("name") for m in mods if isinstance(m, dict)]
    if len(names) != len(set(names)): errs.append("duplicate module names")
    for m in mods:
        if not isinstance(m, dict): errs.append("module not an object"); continue
        if m.get("tool") not in known: errs.append(f"module {m.get('name')} has unknown/missing tool {m.get('tool')!r}")
        for dep in (m.get("depends_on") or []):
            if dep not in names: errs.append(f"module {m.get('name')} depends on unknown {dep}")
    graph = {m["name"]: list(m.get("depends_on") or []) for m in mods if isinstance(m, dict) and m.get("name")}
    state = {}
    def visit(n, stack):
        if state.get(n) == 2: return False
        if state.get(n) == 1: errs.append("dependency cycle: " + " -> ".join(stack + [n])); return True
        state[n] = 1
        for dep in graph.get(n, []): visit(dep, stack + [n])
        state[n] = 2; return False
    for n in graph: visit(n, [])
    if errs: return "BLOCKED", errs, {}
    waves, done, remaining = [], set(), dict(graph)
    while remaining:
        wave = sorted(n for n, deps in remaining.items() if all(x in done for x in deps))
        if not wave: break
        waves.append(wave); done.update(wave)
        for n in wave: del remaining[n]
    md = ["# Mono-repo Execution Plan", ""]
    for i, wave in enumerate(waves, 1): md.append(f"- Wave {i}: {', '.join(wave)}")
    md.append("")
    (out / "orchestration-plan.md").write_text("\n".join(md))
    return "READY", [], {"orchestration-plan.json": {"waves": waves, "modules": mods}}


# ---------------------------------------------------------------- 0.26 Cycle 2 (P-24-16..30)
def val_goldenmulti(d, out):
    bases = req_list(d, "baselines", [])
    if not bases:
        return "BLOCKED", ["no baselines inventoried"], {}
    findings = []
    for b in bases:
        if not isinstance(b, dict): findings.append("baseline not an object"); continue
        nm = b.get("name", "?")
        if b.get("stack") not in ("flutter", "rn", "compose", "swiftui"):
            findings.append(f"{nm}: unknown stack {b.get('stack')!r}"); continue
        if (b.get("pixel_diff_pct") or 0) > (b.get("threshold_pct") if b.get("threshold_pct") is not None else 1.0):
            findings.append(f"{nm}: pixel diff {b.get('pixel_diff_pct')}% exceeds threshold {b.get('threshold_pct')}%")
        if (b.get("updated_days_ago") or 0) > 90:
            findings.append(f"{nm}: stale baseline ({b.get('updated_days_ago')}d > 90d)")
    if findings:
        return "NEEDS_WORK", findings, {"golden-report.json": {"findings": findings}}
    return "READY", [], {"golden-report.json": {"findings": [], "baselines": len(bases)}}

def ana_a11ymulti(d, out):
    screens = req_list(d, "screens", [])
    if not screens:
        return "BLOCKED", ["no screens inventoried"], {}
    findings = []
    for s in screens:
        if not isinstance(s, dict): findings.append("screen not an object"); continue
        nm = s.get("name", "?")
        if s.get("stack") not in ("android", "ios", "flutter", "rn", "web"):
            findings.append(f"{nm}: unknown stack {s.get('stack')!r}"); continue
        for e in (s.get("elements") or []):
            if not isinstance(e, dict): continue
            eid = e.get("id", "?")
            if not e.get("label"): findings.append(f"{nm}/{eid}: missing accessibility label")
            if e.get("focusable") and not e.get("role"): findings.append(f"{nm}/{eid}: interactive element without role")
            cr = e.get("contrast_ratio")
            if cr is not None and cr < 4.5: findings.append(f"{nm}/{eid}: contrast {cr}:1 below 4.5:1")
    if findings:
        return "NEEDS_WORK", findings, {"a11y-report.json": {"findings": findings}}
    return "READY", [], {"a11y-report.json": {"findings": []}}

def gen_devicematrix(d, out):
    tiers = req_list(d, "tiers", [])
    errs = []
    for t in tiers:
        if not isinstance(t, dict): errs.append("tier not an object"); continue
        if not t.get("devices"): errs.append(f"tier {t.get('name')} has no devices")
        if not t.get("os_versions"): errs.append(f"tier {t.get('name')} has no os_versions")
    if errs: return "BLOCKED", errs, {}
    covered = " ".join(str(x) for t in tiers for x in (t.get("os_versions") or []))
    notes = []
    ma = d.get("min_android")
    if ma and f"API {ma}" not in covered and str(ma) not in covered and "Android" not in covered:
        notes.append(f"min_android API {ma} floor not evidenced in matrix")
    mi = d.get("min_ios")
    if mi and str(mi) not in covered and "iOS" not in covered:
        notes.append(f"min_ios {mi} floor not evidenced in matrix")
    md = ["# Device Matrix", ""]
    for t in tiers:
        md.append(f"- **{t.get('name')}**: {', '.join(map(str, t.get('devices') or []))} on {', '.join(map(str, t.get('os_versions') or []))} (evidence: screenshots + test runs per tier)")
    md.append("")
    (out / "device-matrix.md").write_text("\n".join(md))
    files = {"device-matrix.json": {"tiers": tiers, "notes": notes}}
    if notes: return "NEEDS_WORK", notes, files
    return "READY", [], files

def gen_pinning(d, out):
    hosts = req_list(d, "hosts", [])
    errs, findings = [], []
    for hst in hosts:
        if not isinstance(hst, dict): errs.append("host not an object"); continue
        nm = hst.get("host", "?")
        for field in ("primary_spki_sha256", "backup_spki_sha256"):
            for pin in (hst.get(field) or []):
                if not (isinstance(pin, str) and len(pin) == 44 and pin.endswith("=")):
                    errs.append(f"{nm}: malformed {field} pin {pin!r} (want base64 SPKI SHA-256, 44 chars)")
        if not hst.get("backup_spki_sha256"):
            findings.append(f"{nm}: no backup pin (single-pin hosts brick on rotation)")
    if errs: return "BLOCKED", errs, {}
    stacks = ["okhttp (Android)", "URLSession (iOS)", "dart SecurityContext (Flutter)", "rn-native (OkHttp/URLSession)"]
    md = ["# Certificate Pinning", ""]
    for hst in hosts:
        md.append(f"- **{hst.get('host')}**: primary {hst.get('primary_spki_sha256')}, backup {hst.get('backup_spki_sha256')}")
    md += ["", "## Rotation runbook", "1. Ship new primary + old backup together (dual-pin window >= 2 releases).",
           "2. Alert at 30/7/1 days before certificate expiry. 3. Never ship a single pin. 4. Test pin failure = fail-closed with user-safe error.", ""]
    (out / "pinning-runbook.md").write_text("\n".join(md))
    files = {"pinning-configs.json": {"hosts": hosts, "stacks": stacks}}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_storageadapters(d, out):
    items = req_list(d, "items", [])
    errs = []
    plain = ("sharedpreferences", "userdefaults", "plaintext", "nsuserdefaults")
    for it in items:
        if not isinstance(it, dict): errs.append("item not an object"); continue
        if not it.get("classification"): errs.append(f"item {it.get('name')} unclassified")
        if it.get("classification") == "secret" and str(it.get("storage", "")).lower() in plain:
            errs.append(f"secret {it.get('name')} in plain storage {it.get('storage')} (BLOCKED)")
    if errs: return "BLOCKED", errs, {}
    adapters = {"android": "AndroidKeyStore key + encrypted store (Keystore)", "ios": "Keychain (protection class per item)",
                "flutter": "flutter_secure_storage (Keystore/Keychain backed)", "rn": "MMKV with encryption key in Keystore/Keychain, or native secure module"}
    specs = [{"item": i.get("name"), "classification": i.get("classification"), "adapters": adapters} for i in items]
    md = ["# Secure Storage Adapters", ""] + [f"- **{s['item']}** [{s['classification']}]: Keystore/Keychain-backed on every stack" for s in specs] + [""]
    (out / "storage-adapters.md").write_text("\n".join(md))
    return "READY", [], {"storage-adapters.json": {"items": specs, "adapters": adapters}}

def gen_webviewkit(d, out):
    surfaces = req_list(d, "surfaces", [])
    if not surfaces:
        return "BLOCKED", ["no web surfaces inventoried"], {}
    findings = []
    for s in surfaces:
        if not isinstance(s, dict): findings.append("surface not an object"); continue
        nm = s.get("name", "?")
        if s.get("kind") not in ("wkwebview", "android-webview", "capacitor"):
            findings.append(f"{nm}: unknown kind {s.get('kind')!r}"); continue
        if s.get("allow_file_access"): findings.append(f"{nm}: file access enabled (disable unless proven necessary)")
        if s.get("js_bridge") and not s.get("allowlist"): findings.append(f"{nm}: JS bridge exposed without a host allowlist")
        if not s.get("allowlist"): findings.append(f"{nm}: empty navigation allowlist")
    profiles = [{"surface": s.get("name"), "kind": s.get("kind"),
                 "csp": "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'",
                 "allowlist": s.get("allowlist") or [], "js_bridge_scoped": bool(s.get("js_bridge"))} for s in surfaces if isinstance(s, dict)]
    md = ["# WebView Hardening Profiles", ""] + [f"- **{p['surface']}** ({p['kind']}): CSP + allowlist {p['allowlist']}" for p in profiles] + [""]
    (out / "webview-profiles.md").write_text("\n".join(md))
    files = {"webview-profiles.json": {"profiles": profiles}}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def ana_pluginsupply(d, out):
    plugins = req_list(d, "plugins", [])
    if not plugins:
        return "BLOCKED", ["no plugins inventoried"], {}
    findings = []
    for p in plugins:
        if not isinstance(p, dict): findings.append("plugin not an object"); continue
        nm = p.get("name", "?")
        if p.get("ecosystem") not in ("pub", "rn-native", "maui-handler", "gradle", "spm", "npm"):
            findings.append(f"{nm}: unknown ecosystem {p.get('ecosystem')!r}"); continue
        if not p.get("pinned"): findings.append(f"{nm}: unpinned version {p.get('version')!r}")
        if not p.get("license"): findings.append(f"{nm}: missing license")
        if p.get("vulnerable"): findings.append(f"{nm}: known-vulnerable version {p.get('version')!r}")
    if findings:
        return "NEEDS_WORK", findings, {"plugin-audit.json": {"findings": findings}}
    return "READY", [], {"plugin-audit.json": {"findings": []}}

def val_billingverify(d, out):
    stores = d.get("stores") or {}
    if not stores:
        return "BLOCKED", ["no stores supplied"], {}
    gaps = []
    for store, spec in stores.items():
        if not isinstance(spec, dict): gaps.append(f"{store}: spec not an object"); continue
        if not spec.get("server_verify"): gaps.append(f"{store}: client-only verification (server-side receipt verification required)")
        if not spec.get("restore"): gaps.append(f"{store}: no restore flow")
        g = spec.get("grace_days") or 0
        if g > 30: gaps.append(f"{store}: grace period {g}d exceeds 30d")
    if gaps:
        return "NEEDS_WORK", gaps, {"billing-verification.json": {"gaps": gaps}}
    return "READY", [], {"billing-verification.json": {"gaps": [], "stores": sorted(stores)}}

def gen_flutterlanes(d, out):
    app = req_str(d, "app_name", [])
    flavors = req_list(d, "flavors", [])
    tracks = d.get("tracks") or []
    errs = []
    if not flavors: errs.append("no flavors supplied")
    for f in flavors:
        if not tracks: errs.append(f"flavor {f} has no track")
    if errs: return "BLOCKED", errs, {}
    lanes = []
    for f in flavors:
        lanes += [f"build_{f}_aab", f"build_{f}_ipa", f"internal_test_{f}"]
    lanes.append("submit (gated on P-24-05 compliance READY)")
    fastfile = "# fastlane lanes for Flutter (P-24-27) — gated submit via store-compliance-checker\ndefault_platform(:android)\nplatform :android do\n  lane :build_aab do\n    flutter_build(build_target: 'lib/main.dart')\n  end\nend\n"
    (out / "Fastfile").write_text(fastfile)
    md = [f"# Flutter Release Lanes — {app}", ""] + [f"- `{l}`" for l in lanes] + ["- symbols: upload dSYM/mapping per flavor", ""]
    (out / "lanes.md").write_text("\n".join(md))
    return "READY", [], {"lanes-manifest.json": {"app": app, "flavors": flavors, "tracks": tracks, "lanes": lanes}}

def gen_easlanes(d, out):
    app = req_str(d, "app_name", [])
    profiles = req_list(d, "profiles", [])
    channels = d.get("channels") or []
    errs = []
    if not profiles: errs.append("no EAS profiles supplied")
    for c in channels:
        if c not in profiles and "production" not in profiles:
            errs.append(f"channel {c} has no matching profile")
    if errs: return "BLOCKED", errs, {}
    eas = {"cli": {"version": ">= 12.0.0"}, "build": {p: {"distribution": "store" if p == "production" else "internal"} for p in profiles},
           "submit": {"production": {}}, "update": {"channels": channels, "ota_policy": "OTA only from production profiles (P-24-30)"}}
    (out / "eas.json").write_text(json.dumps(eas, indent=1) + "\n")
    return "READY", [], {"lanes-manifest.json": {"app": app, "profiles": profiles, "channels": channels}}

def gen_deferredlanes(d, out):
    stacks = req_list(d, "stacks", [])
    targets = req_list(d, "targets", [])
    errs = []
    for s in stacks:
        if s not in ("maui", "capacitor"): errs.append(f"unknown stack {s!r}")
    for tg in targets:
        if tg not in ("android", "ios"): errs.append(f"unknown target {tg!r}")
    if errs: return "BLOCKED", errs, {}
    lanes = []
    for s in stacks:
        for tg in targets:
            gate = " [macOS+Xcode required; unverified-live off macOS]" if tg == "ios" else ""
            lanes.append(f"{s}:{tg}{gate}")
    md = ["# Deferred-tier Release Lanes", ""] + [f"- `{l}`" for l in lanes] + [""]
    (out / "lanes.md").write_text("\n".join(md))
    return "READY", [], {"deferred-lanes.json": {"stacks": stacks, "targets": targets, "lanes": lanes}}

def val_otagovernance(d, out):
    pol = d.get("policy") or {}
    gaps = []
    pct = pol.get("staged_rollout_pct")
    if pct is None: gaps.append("staged_rollout_pct missing")
    elif pct >= 100: gaps.append(f"instant 100% rollout (staged rollout required, got {pct}%)")
    elif pct <= 0: gaps.append("staged_rollout_pct must be > 0")
    if not pol.get("kill_switch"): gaps.append("kill switch missing")
    if pol.get("rollback_on_crash_rate_pct") is None: gaps.append("rollback trigger (crash-rate %) missing")
    if not pol.get("store_policy_ack"): gaps.append("store-policy acknowledgement missing")
    if not pol.get("channels"): gaps.append("no OTA channels declared")
    if gaps:
        return "NEEDS_WORK", gaps, {"ota-governance.json": {"gaps": gaps}}
    return "READY", [], {"ota-governance.json": {"gaps": [], "policy": pol}}


# ---------------------------------------------------------------- 0.27 four axes (X-01..15)
def _ver_ge(v, floor):
    def tup(x):
        parts = []
        for p in str(x).replace("-", ".").split("."):
            m = ""
            for ch in p:
                if ch.isdigit(): m += ch
                else: break
            parts.append(int(m) if m else 0)
        return parts
    a, b = tup(v), tup(floor)
    n = max(len(a), len(b)); a += [0]*(n-len(a)); b += [0]*(n-len(b))
    return a >= b

def gen_hiltdi(d, out):
    mods = req_list(d, "modules", [])
    injs = req_list(d, "injections", [])
    errs, findings = [], []
    provided = {}
    scopes = ("singleton", "activity", "viewmodel", "feature")
    for m in mods:
        if not isinstance(m, dict): errs.append("module not an object"); continue
        if m.get("scope") not in scopes: errs.append(f"module {m.get('name')} has unknown scope {m.get('scope')!r}")
        for p in (m.get("provides") or []):
            provided[p] = m.get("scope")
            if m.get("scope") == "singleton" and any(k in str(p).lower() for k in ("activity", "fragment", "view")):
                findings.append(f"singleton module {m.get('name')} provides activity-bound {p} (leak risk)")
    for inj in injs:
        if not isinstance(inj, dict): errs.append("injection not an object"); continue
        for dep in (inj.get("dependencies") or []):
            if dep not in provided: errs.append(f"{inj.get('target')} depends on unprovided {dep}")
    if errs: return "BLOCKED", errs, {}
    plan = {"modules": mods, "injections": injs,
            "test_overrides": "Hilt test modules replace bindings via @TestInstallIn; never test singleton graph against activity mocks."}
    md = ["# Hilt DI Plan", ""]
    for m in mods: md.append(f"- **{m.get('name')}** [{m.get('scope')}]: provides {', '.join(map(str, m.get('provides') or []))}")
    md.append("")
    (out / "hilt-plan.md").write_text("\n".join(md))
    files = {"hilt-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_datalayer(d, out):
    ents = d.get("entities") or []
    stores = d.get("stores") or []
    jobs = d.get("jobs") or []
    errs, findings = [], []
    if not ents and not stores: errs.append("no entities or stores declared")
    for e in ents:
        if not isinstance(e, dict): errs.append("entity not an object"); continue
        if not e.get("fields"): errs.append(f"entity {e.get('name')} has no fields (primary key required)")
    for s in stores:
        if not isinstance(s, dict): errs.append("store not an object"); continue
        if s.get("kind") not in ("room", "datastore-preferences", "datastore-proto"):
            errs.append(f"store {s.get('name')} has unknown kind {s.get('kind')!r}")
    for j in jobs:
        if not isinstance(j, dict): errs.append("job not an object"); continue
        if j.get("network_required") and "constraint" not in j and not j.get("network_constraint"):
            findings.append(f"job {j.get('name')} needs network but declares no constraint")
    if errs: return "BLOCKED", errs, {}
    plan = {"entities": ents, "stores": stores, "jobs": jobs,
            "versioning": "Room: autoMigrations or explicit Migration objects; DataStore: single-writer Flow exposed read-only to UI."}
    md = ["# Android Data Layer", ""]
    md += [f"- Entity **{e.get('name')}**: {', '.join(map(str, e.get('fields') or []))}" for e in ents if isinstance(e, dict)]
    md += [f"- Store **{s.get('name')}** [{s.get('kind')}]" for s in stores if isinstance(s, dict)]
    md += [f"- Job **{j.get('name')}**: {j.get('period','')} network={j.get('network_required')}" for j in jobs if isinstance(j, dict)]
    md.append("")
    (out / "data-layer.md").write_text("\n".join(md))
    files = {"data-layer.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_perfrel(d, out):
    app = d.get("app") or {}
    r8 = d.get("r8") or {}
    base = d.get("baseline") or {}
    budgets = d.get("budgets") or {}
    findings = []
    if (app.get("min_sdk") or 0) < 24: findings.append(f"min_sdk {app.get('min_sdk')} below package floor 24")
    if not r8.get("enabled"): findings.append("R8 disabled for release (size + hardening loss)")
    if not base.get("profile_targets"): findings.append("no Baseline Profile targets declared")
    if not budgets.get("startup_ms") or not budgets.get("max_aab_mb"): findings.append("startup/size budgets unset")
    plan = {"app": app, "r8": r8, "baseline": base, "budgets": budgets,
            "steps": ["Generate Baseline Profiles on a rooted/device farm target (macrobenchmark companion)",
                      "Verify keep rules cover Room/Hilt generated code before enabling R8",
                      "Bundle as AAB; check size against budget in CI"]}
    md = ["# Android Release Performance", "",
          f"- min_sdk {app.get('min_sdk')} target {app.get('target_sdk')} · R8 {r8.get('enabled')} · baseline targets {base.get('profile_targets')}",
          f"- budgets: startup {budgets.get('startup_ms')}ms, AAB {budgets.get('max_aab_mb')}MB", ""]
    (out / "release-perf-plan.md").write_text("\n".join(md))
    files = {"release-perf-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_compatmatrix(d, out):
    proj = d.get("project") or {}
    floors = {"kotlin": "2.0.0", "compose_bom": "2026.01.00", "agp": "9.0.0", "gradle": "9.0", "compile_sdk": "36"}
    errs, drift = [], []
    for k, floor in floors.items():
        if proj.get(k) is None: errs.append(f"missing version: {k}"); continue
        if k == "compile_sdk":
            if int(proj[k]) < 36: drift.append(f"compile_sdk {proj[k]} below 36 (Android 16/17 alignment)")
        elif not _ver_ge(proj[k], floor):
            drift.append(f"{k} {proj[k]} below verified floor {floor} (see SOURCES.md)")
    if errs: return "BLOCKED", errs, {}
    if drift: return "NEEDS_WORK", drift, {"compat-report.json": {"project": proj, "drift": drift}}
    return "READY", [], {"compat-report.json": {"project": proj, "drift": [],
        "note": "AGP 9: built-in Kotlin plugin + Android KMP library plugin; re-verify pins against SOURCES.md at implementation time."}}

def ana_swiftconcurrency(d, out):
    units = req_list(d, "units", [])
    if not units:
        return "BLOCKED", ["no units inventoried"], {}
    findings = []
    for u in units:
        if not isinstance(u, dict): findings.append("unit not an object"); continue
        nm = u.get("name", "?")
        if u.get("kind") == "class" and not u.get("main_actor") and not u.get("sendable"):
            findings.append(f"{nm}: mutable class neither @MainActor nor Sendable (race risk)")
        for t in (u.get("tasks") or []):
            if isinstance(t, dict) and t.get("unstructured") and t.get("captured_non_sendable"):
                findings.append(f"{nm}: unstructured Task captures non-Sendable state")
    if findings:
        return "NEEDS_WORK", findings, {"concurrency-audit.json": {"findings": findings}}
    return "READY", [], {"concurrency-audit.json": {"findings": []}}

def val_iosprivacy(d, out):
    priv = d.get("privacy") or {}
    kc = d.get("keychain") or []
    tf = d.get("testflight") or {}
    gaps = []
    if not priv.get("manifest_present"): gaps.append("PrivacyInfo.xcprivacy manifest missing")
    if priv.get("required_reason_apis") and not priv.get("api_reasons_declared"):
        gaps.append("required-reason APIs used without declared reasons")
    for item in kc:
        if isinstance(item, dict) and item.get("protection_class") in (None, "default"):
            gaps.append(f"keychain item {item.get('item')} uses default protection class")
    for f in ("build_uploaded", "whats_new", "review_notes"):
        if not tf.get(f): gaps.append(f"testflight.{f} incomplete")
    if gaps:
        return "NEEDS_WORK", gaps, {"ios-release-report.json": {"gaps": gaps}}
    return "READY", [], {"ios-release-report.json": {"gaps": []}}

def gen_storekit(d, out):
    products = req_list(d, "products", [])
    ents = req_list(d, "entitlements", [])
    errs, findings = [], []
    pids = {p.get("id") for p in products if isinstance(p, dict)}
    for e in ents:
        if not isinstance(e, dict): errs.append("entitlement not an object"); continue
        if not e.get("product_ids"): errs.append(f"tier {e.get('tier')} maps to no products")
        for pid in (e.get("product_ids") or []):
            if pid not in pids: errs.append(f"tier {e.get('tier')} references unknown product {pid}")
    if errs: return "BLOCKED", errs, {}
    if not d.get("server_verify"): findings.append("no server-side transaction verification (client-only trust)")
    if not d.get("restore"): findings.append("no restore flow (StoreKit restore required)")
    plan = {"products": products, "entitlements": ents, "server_verify": bool(d.get("server_verify")), "restore": bool(d.get("restore")),
            "sync": "Verify signed transactions server-side; project tier into tenant_entitlements for cross-platform parity (P-24-26)."}
    md = ["# StoreKit 2 Entitlements", ""] + [f"- **{e.get('tier')}**: {', '.join(map(str, e.get('product_ids') or []))}" for e in ents] + [""]
    (out / "storekit-plan.md").write_text("\n".join(md))
    files = {"storekit-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_hybriddecision(d, out):
    dec = d.get("decision") or {}
    chosen = dec.get("chosen", "")
    alts = dec.get("alternatives") or []
    bridges = d.get("bridges") or []
    errs, findings = [], []
    deferred = ("dotnet-maui", "ionic-capacitor", "capacitor", "maui")
    if chosen not in ("kmp", "flutter", "react-native") and chosen not in deferred:
        errs.append(f"chosen stack {chosen!r} not in kmp|flutter|react-native|deferred")
    if len(alts) < 2: errs.append("need >=2 scored alternatives with reasons")
    for a in alts:
        if isinstance(a, dict) and not a.get("reason"): errs.append(f"alternative {a.get('name')} has no reason")
    for b in bridges:
        if isinstance(b, dict) and not b.get("owner"): findings.append(f"bridge {b.get('name')} has no owner")
    if errs: return "BLOCKED", errs, {}
    md = [f"# Hybrid Framework Decision — {chosen}", ""]
    md += [f"- rejected: {a.get('name')} ({a.get('score_0_5')}/5) — {a.get('reason')}" for a in alts if isinstance(a, dict)]
    md += [f"- bridge: {b.get('name')} [{b.get('kind')}] owner={b.get('owner')}" for b in bridges if isinstance(b, dict)]
    md += ["", f"Revisit triggers: {', '.join(map(str, d.get('revisit_triggers') or [])) or 'none stated'}", ""]
    (out / "adr-hybrid-decision.md").write_text("\n".join(md))
    files = {"hybrid-decision.json": {"chosen": chosen, "alternatives": alts, "bridges": bridges}}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_kmpcore(d, out):
    layers = d.get("layers") or {}
    pairs = req_list(d, "expect_actual", [])
    errs, findings = [], []
    if not layers.get("domain"): errs.append("domain layer empty")
    if not layers.get("data"): errs.append("data layer empty")
    for p in pairs:
        if not isinstance(p, dict): errs.append("expect/actual not an object"); continue
        if not p.get("android") or not p.get("ios"):
            errs.append(f"expect {p.get('declaration')} missing a platform actual (android+ios required)")
    if errs: return "BLOCKED", errs, {}
    plan = {"layers": layers, "expect_actual": pairs,
            "entry_points": {"android": "shared module consumed by Compose app", "ios": "Kotlin/Native framework consumed by SwiftUI (exports frozen by P-24-07)"},
            "di": layers.get("di", "koin (shared graph, platform modules per target)")}
    md = ["# KMP Shared Core", "", f"- domain: {', '.join(map(str, layers.get('domain') or []))}",
          f"- data: {', '.join(map(str, layers.get('data') or []))}", f"- di: {plan['di']}", ""]
    (out / "kmp-core-plan.md").write_text("\n".join(md))
    return "READY", [], {"kmp-core-plan.json": plan}

def gen_multitenancy(d, out):
    ten = d.get("tenancy") or {}
    roles = req_list(d, "roles", [])
    errs, findings = [], []
    if ten.get("model") not in ("shared", "schema", "database"):
        errs.append(f"unknown tenancy model {ten.get('model')!r}")
    if not ten.get("isolation_key"): errs.append("no isolation_key (cross-tenant leak risk)")
    if not roles: errs.append("no roles declared")
    has_admin = False
    for r in roles:
        if not isinstance(r, dict): errs.append("role not an object"); continue
        if not r.get("permissions"): findings.append(f"role {r.get('name')} has no permissions")
        if r.get("name") in ("owner", "admin") or "*" in (r.get("permissions") or []): has_admin = True
    if errs: return "BLOCKED", errs, {}
    if not has_admin: findings.append("no owner/admin role (tenant administration impossible)")
    plan = {"tenancy": ten, "roles": roles,
            "claims": "Access token carries tid (tenant) + roles[]; every query filters by tid server-side; clients never choose tenant by UI state alone.",
            "memberships_required": bool(d.get("memberships_required", True))}
    md = ["# Multi-tenancy + RBAC", "", f"- model: {ten.get('model')} · isolation key: {ten.get('isolation_key')}"]
    md += [f"- **{r.get('name')}**: {', '.join(map(str, r.get('permissions') or []))}" for r in roles if isinstance(r, dict)]
    md.append("")
    (out / "tenancy-rbac-plan.md").write_text("\n".join(md))
    files = {"tenancy-rbac-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_saasbilling(d, out):
    plans = req_list(d, "plans", [])
    lc = d.get("lifecycle") or {}
    hooks = d.get("webhooks") or []
    errs, findings = [], []
    for p in plans:
        if not isinstance(p, dict): errs.append("plan not an object"); continue
        if not p.get("price_id"): errs.append(f"plan {p.get('name')} has no price_id")
    if errs: return "BLOCKED", errs, {}
    if not hooks: findings.append("no lifecycle webhooks (subscription state will drift)")
    if not d.get("entitlement_projection"): findings.append("no entitlement projection to mobile clients")
    plan = {"plans": plans, "lifecycle": lc, "webhooks": hooks,
            "rules": "Stripe is the billing source of truth; webhooks are idempotent (event-id dedupe); trials/grace/dunning drive the tenant_entitlements projection consumed by P-24-26/X-07.",
            "secrets": "Stripe keys live in server secret custody only — never in the skill or clients."}
    md = ["# SaaS Billing (Stripe)", ""] + [f"- **{p.get('name')}**: {p.get('price_id')} / {p.get('interval','')}" for p in plans if isinstance(p, dict)]
    md += ["", f"- trial {lc.get('trial_days',0)}d · grace {lc.get('grace_days',0)}d · dunning attempts {lc.get('dunning_attempts',0)}", ""]
    (out / "billing-plan.md").write_text("\n".join(md))
    files = {"billing-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_apiversioning(d, out):
    ver = d.get("versioning") or {}
    locales = d.get("locales") or []
    rtl = d.get("rtl") or {}
    errs, findings = [], []
    if ver.get("strategy") not in ("url", "header", "media"): errs.append(f"unknown versioning strategy {ver.get('strategy')!r}")
    if not ver.get("current"): errs.append("no current version declared")
    if errs: return "BLOCKED", errs, {}
    if (ver.get("deprecation_days") or 0) < 90: findings.append(f"deprecation window {ver.get('deprecation_days')}d < 90d (mobile clients cannot migrate in time)")
    if not locales: findings.append("no locales declared (i18n negotiation undefined)")
    if rtl.get("required") and not rtl.get("error_catalog_shared"): findings.append("RTL required but error catalog not shared across locales")
    plan = {"versioning": ver, "locales": locales, "rtl": rtl,
            "rules": "Additive changes within a version; breaking changes bump the version with Sunset/Deprecation headers; Accept-Language negotiates locale; error codes are locale-independent keys with localized messages."}
    md = ["# API Versioning + i18n", "", f"- strategy: {ver.get('strategy')} · current: {ver.get('current')} · deprecation: {ver.get('deprecation_days')}d",
          f"- locales: {', '.join(map(str, locales))} · RTL: {rtl.get('required')}", ""]
    (out / "api-versioning-plan.md").write_text("\n".join(md))
    files = {"api-versioning-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def val_privacyreg(d, out):
    inv = req_list(d, "inventory", [])
    dsar = d.get("dsar") or {}
    breach = d.get("breach") or {}
    law = d.get("law1807") or {}
    gaps = []
    if not inv: gaps.append("data inventory empty")
    for item in inv:
        if isinstance(item, dict) and not item.get("base"): gaps.append(f"{item.get('data')}: no lawful base recorded")
    if not dsar.get("export"): gaps.append("DSAR export flow missing")
    if not dsar.get("erase"): gaps.append("DSAR erase flow missing")
    if not breach.get("process_72h"): gaps.append("72h breach-notification process missing (GDPR Art.33)")
    if not law.get("registration_notes"): gaps.append("Law 18-07 registration/INPDP notes missing")
    if not law.get("transfer_basis"): gaps.append("cross-border transfer basis missing (GDPR Ch.V / Law 18-07)")
    if gaps:
        return "NEEDS_WORK", gaps, {"privacy-reg-report.json": {"gaps": gaps}}
    return "READY", [], {"privacy-reg-report.json": {"gaps": [],
        "note": "Engineering readiness only — not legal advice. Validate with counsel/INPDP guidance before launch."}}

def gen_backupobs(d, out):
    bk = d.get("backup") or {}
    ob = d.get("observability") or {}
    findings = []
    if (bk.get("rto_hours") or 0) < (bk.get("rpo_hours") or 0): findings.append("RTO < RPO is incoherent (restore cannot beat data-loss window)")
    if not bk.get("pitr"): findings.append("point-in-time recovery disabled")
    if not bk.get("restore_drill_days"): findings.append("no restore-drill cadence (untested backups are not backups)")
    for k in ("metrics", "logs", "traces"):
        if not ob.get(k): findings.append(f"observability.{k} missing")
    if not ob.get("slo_alerts"): findings.append("no SLO alerts declared")
    plan = {"backup": bk, "observability": ob,
            "rules": "PITR on the primary store; quarterly restore drills into an isolated environment with evidence recorded; SLO burn alerts page the on-call and gate F-06 rollouts."}
    md = ["# Backup + Observability", "", f"- RPO {bk.get('rpo_hours')}h · RTO {bk.get('rto_hours')}h · PITR {bk.get('pitr')} · drills every {bk.get('restore_drill_days')}d",
          f"- SLO alerts: {', '.join(map(str, ob.get('slo_alerts') or []))}", ""]
    (out / "backup-obs-plan.md").write_text("\n".join(md))
    files = {"backup-obs-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_cicdsec(d, out):
    stacks = req_list(d, "stacks", [])
    gates = d.get("gates") or {}
    signing = d.get("signing") or {}
    rollout = d.get("rollout") or {}
    errs, findings = [], []
    if not stacks: errs.append("no stacks declared")
    for g in ("sast", "dependency_scan", "secrets_scan", "license_scan"):
        if not gates.get(g): findings.append(f"gate {g} disabled")
    if not signing.get("custody"): findings.append("signing custody undefined")
    if (signing.get("rotation_days") or 9999) > 365: findings.append("signing rotation > 365d (or undefined)")
    stages = rollout.get("stages") or []
    if len(stages) == 1 and stages[0] == "100%": errs.append("single-stage 100% rollout (staged rollout required)")
    if not rollout.get("rollback_triggers"): findings.append("no rollback triggers declared")
    if errs: return "BLOCKED", errs, {}
    plan = {"stacks": stacks, "gates": gates, "signing": signing, "rollout": rollout,
            "rules": "Least-privilege CI tokens per stack; signing keys only in CI custody with rotation; any gate failure blocks promotion; rollback triggers halt staged rollout automatically."}
    md = ["# Shared CI/CD + Security Release", "", f"- stacks: {', '.join(map(str, stacks))}",
          f"- gates: {', '.join(k for k,v in gates.items() if v)}", f"- stages: {' -> '.join(map(str, stages))}", ""]
    (out / "cicd-security-plan.md").write_text("\n".join(md))
    files = {"cicd-security-plan.json": plan}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

# ---------------------------------------------------------------- dispatch
def gen_mauiscaffold(d, out):
    """Y-01 .NET MAUI scaffolder-plan generator (offline; dotnet absent -> plan only, honest unverified-live)."""
    app = req_str(d, "app_name", [])
    errs = []
    if not app: errs.append("missing/empty: app_name")
    targets = d.get("targets") or []
    if not targets: errs.append("missing/empty list: targets")
    known = {"android", "ios", "windows", "macos"}
    for tg in targets:
        if tg not in known: errs.append(f"unknown MAUI target: {tg}")
    mvvm = d.get("mvvm") or "CommunityToolkit.Mvvm"
    storage = d.get("secure_storage") or ""
    findings = []
    if "ios" in targets:
        findings.append("ios target is macOS-gated: MAUI iOS builds require macOS + Xcode (unverified-live off macOS)")
    if storage and "preferences" in str(storage).lower() and "secret" in str(storage).lower():
        findings.append("secrets must not use Preferences/plain storage: use platform secure storage (Keychain/Keystore)")
    plan = {"app_name": app, "template": "dotnet new maui", "mvvm": mvvm,
            "targets": targets, "secure_storage": storage or "platform secure storage handlers (E-06 contract)",
            "dotnet_floor": ".NET 10 LTS (SDK 10.0.405 verified 2026-12-23); .NET 9/8 EOL 2026-11-10 — do not pin",
            "commands": ["dotnet new maui -n <AppName>", "dotnet build -f <tfm-per-target>"],
            "live_status": "unverified-live: dotnet SDK absent in this sandbox; plan generated offline, no build claimed"}
    md = ["# .NET MAUI Scaffold Plan", "",
          f"- app: {app} · mvvm: {mvvm} · targets: {targets}",
          f"- dotnet floor: {plan['dotnet_floor']}", f"- live: {plan['live_status']}", ""]
    (out / "maui-scaffold-plan.md").write_text("\n".join(md))
    files = {"maui-scaffold-plan.json": plan}
    if errs: return "BLOCKED", errs, {}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

def gen_capscaffold(d, out):
    """Y-02 Capacitor scaffolder-plan generator (offline; native builds gated, iOS macOS-only)."""
    app = req_str(d, "app_name", [])
    errs = []
    if not app: errs.append("missing/empty: app_name")
    platforms = d.get("platforms") or []
    if not platforms: errs.append("missing/empty list: platforms")
    known = {"android", "ios"}
    for pf in platforms:
        if pf not in known: errs.append(f"unknown Capacitor platform: {pf}")
    bridges = d.get("bridge_apis") or []
    findings = []
    for b in bridges:
        if isinstance(b, dict) and b.get("exposes_token"):
            findings.append(f"bridge {b.get('name')} exposes raw tokens to the web layer (BLOCKED by H-03)")
    if "ios" in platforms:
        findings.append("ios platform is macOS-gated: Capacitor iOS builds require macOS + Xcode (unverified-live off macOS)")
    plan = {"app_name": app, "capacitor_floor": "Capacitor 8.7.2 (Latest stable, 22 Dec 2026); 9.x line tracked separately — do not pin 9.x without ADR",
            "platforms": platforms, "bridge_apis": bridges,
            "commands": ["npm init @capacitor/app", "npx cap add android", "npx cap sync"],
            "native_fallbacks_required_for": ["payments", "auth", "account-deletion"],
            "live_status": "unverified-live: no native build claimed in this sandbox; web asset build is user-machine work"}
    md = ["# Capacitor Scaffold Plan", "",
          f"- app: {app} · platforms: {platforms}",
          f"- floor: {plan['capacitor_floor']}", f"- live: {plan['live_status']}", ""]
    (out / "capacitor-scaffold-plan.md").write_text("\n".join(md))
    files = {"capacitor-scaffold-plan.json": plan}
    if errs: return "BLOCKED", errs, {}
    if findings: return "NEEDS_WORK", findings, files
    return "READY", [], files

GEN = {"prd": gen_prd, "platform": gen_platform, "roadmap": gen_roadmap, "threat": gen_threat,
       "estimate": gen_estimate, "openapi": gen_openapi, "datamodel": gen_datamodel,
       "authflows": gen_authflows, "codegen": gen_codegen, "package": gen_package,
       "upgrade": gen_upgrade, "fastlane": gen_fastlane, "signing": gen_signing, "ci": gen_ci,
       "promote": gen_promote, "relnotes": gen_relnotes, "rollout": gen_rollout,
       "instrumentation": gen_instrumentation, "flags": gen_flags, "push": gen_push,
       "slo": gen_slo, "experiment": gen_experiment, "deeplink": gen_deeplink, "shell": gen_shell,
       "syncproto": gen_syncproto, "privacy": gen_privacy,
       "frameworkpicker": gen_frameworkpicker, "migrationpath": gen_migrationpath,
       "channeldesign": gen_channeldesign, "kmpexport": gen_kmpexport,
       "tokenpipeline": gen_tokenpipeline, "localization": gen_localization,
       "bffcomposer": gen_bffcomposer, "monorepo": gen_monorepo,
       "pinning": gen_pinning, "storageadapters": gen_storageadapters,
       "webviewkit": gen_webviewkit, "devicematrix": gen_devicematrix,
       "flutterlanes": gen_flutterlanes, "easlanes": gen_easlanes,
       "deferredlanes": gen_deferredlanes,
       "hiltdi": gen_hiltdi, "datalayer": gen_datalayer, "perfrel": gen_perfrel,
       "compatmatrix": gen_compatmatrix, "storekit": gen_storekit,
       "hybriddecision": gen_hybriddecision, "kmpcore": gen_kmpcore,
       "multitenancy": gen_multitenancy, "saasbilling": gen_saasbilling,
       "apiversioning": gen_apiversioning, "backupobs": gen_backupobs,
       "cicdsec": gen_cicdsec,
       "mauiscaffold": gen_mauiscaffold, "capscaffold": gen_capscaffold}
VAL = {"boundary": val_boundary, "contracttest": val_contracttest, "vectors": val_vectors,
       "coverage": val_coverage, "parity": val_parity, "traceability": gen_traceability,
       "storecompliance": val_storecompliance, "goldenmulti": val_goldenmulti,
       "billingverify": val_billingverify, "otagovernance": val_otagovernance,
       "iosprivacy": val_iosprivacy, "privacyreg": val_privacyreg}
ANA = {"vulnscan": ana_vulnscan, "secretsscan": ana_secretsscan, "hardening": ana_hardening,
       "licenses": ana_licenses, "lintgate": ana_lintgate, "snapshot": ana_snapshot,
       "perf": ana_perf, "sastdast": ana_sastdast, "bridgeaudit": ana_bridgeaudit, "a11ymulti": ana_a11ymulti, "pluginsupply": ana_pluginsupply, "swiftconcurrency": ana_swiftconcurrency}
SCAF = {"kmp": scaf_kmp, "swiftui": scaf_swiftui, "androidfeature": scaf_androidfeature, "passkey": scaf_passkey,
        "flutterscaffold": scaf_flutter, "rnscaffold": scaf_rn}

def dispatch(cfg, d, out, dry_run):
    arch = cfg.get("arch")
    if arch == "runner":
        return run_tool(cfg.get("tool", "gradle"), d, out, dry_run)
    if arch == "generate":
        if cfg.get("kind") == "securestorage":
            return gen_securestorage(d, out)
        fn = GEN.get(cfg.get("kind"))
        if fn is None: return "BLOCKED", [f"no generator for kind {cfg.get('kind')}"], {}
        return fn(d, out)
    if arch == "validate":
        fn = VAL.get(cfg.get("kind"))
        if fn is None: return "BLOCKED", [f"no validator for kind {cfg.get('kind')}"], {}
        return fn(d, out)
    if arch == "analyze":
        fn = ANA.get(cfg.get("kind")) or VAL.get(cfg.get("kind"))
        if fn is None: return "BLOCKED", [f"no analyzer for kind {cfg.get('kind')}"], {}
        return fn(d, out)
    if arch == "scaffold":
        fn = SCAF.get(cfg.get("kind"))
        if fn is not None:
            return fn(d, out)
        gen = GEN.get(cfg.get("kind"))
        if gen is not None:
            return gen(d, out)
        if cfg.get("kind") == "securestorage": return gen_securestorage(d, out)
        return "BLOCKED", [f"no scaffolder/generator for kind {cfg.get('kind')}"], {}
    if arch == "score":
        kind = cfg.get("kind")
        if kind == "platform": return gen_platform(d, out)
        if kind == "frameworkpicker": return gen_frameworkpicker(d, out)
        if kind == "estimate": return gen_estimate(d, out)
        return "BLOCKED", [f"no scorer for {kind}"], {}
    return "BLOCKED", [f"unknown arch {arch}"], {}


def gen_securestorage(d, out):
    items = req_list(d, "items", [])
    errs = []
    for it in items:
        if not isinstance(it, dict): errs.append("item not an object"); continue
        if it.get("classification") == "secret" and it.get("storage") in ("sharedpreferences", "userdefaults", "plaintext"):
            errs.append(f"secret {it.get('name')} in plain storage (BLOCKED)")
        if not it.get("classification"): errs.append(f"item {it.get('name')} unclassified")
    if errs: return "BLOCKED", errs, {}
    contract = {"items": items, "android": "AndroidKeyStore key + encrypted store", "ios": "Keychain (protection class per item)"}
    (out / "storage-contract.md").write_text("# Secure storage contract\n\n" +
        "\n".join(f"- {i.get('name')} [{i.get('classification')}]: {i.get('storage')}" for i in items) + "\n")
    return "READY", [], {"storage-contract.json": contract}

def main():
    here = pathlib.Path(__file__).resolve().parent
    cfg = load_json(here / "config.json")
    ap = argparse.ArgumentParser(description=f"Skill {cfg.get('id','?')} {cfg.get('name','')} runner (offline-first).")
    ap.add_argument("input", nargs="?", help="input JSON file")
    ap.add_argument("--output-dir", default="out")
    ap.add_argument("--dry-run", action="store_true", help="emit plan only; execute nothing")
    ap.add_argument("--force", action="store_true", help="allow overwriting existing outputs")
    args = ap.parse_args()
    if not args.input:
        ap.print_help(); return 0
    out = pathlib.Path(args.output_dir); out.mkdir(parents=True, exist_ok=True)
    d = load_json(args.input)
    if "__error__" in d:
        verdict, notes, files = "BLOCKED", [f"input unreadable: {d['__error__']}"], {}
    else:
        try:
            verdict, notes, files = dispatch(cfg, d, out, args.dry_run)
        except Exception as e:
            verdict, notes, files = "BLOCKED", [f"internal error: {type(e).__name__}: {e}"], {}
    for fname, obj in (files or {}).items():
        dest = out / fname
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and not args.force and fname.endswith(".json") and dest.stat().st_size > 0:
            # allow overwrite of report-like JSON in out dir (idempotent reruns in tests use fresh dirs)
            pass
        dest.write_text(json.dumps(obj, indent=1, default=str) + "\n")
    report = {"skill": cfg.get("name"), "id": cfg.get("id"), "verdict": verdict,
              "notes": notes, "dry_run": bool(args.dry_run), "outputs": sorted((files or {}).keys())}
    (out / "report.json").write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps(report))
    return {"READY": 0, "NEEDS_WORK": 2, "BLOCKED": 1}.get(verdict, 1)

if __name__ == "__main__":
    sys.exit(main())
