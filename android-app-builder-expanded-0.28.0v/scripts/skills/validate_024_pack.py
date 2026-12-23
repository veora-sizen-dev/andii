#!/usr/bin/env python3
"""Validate 0.24.0 additions: framework modules, integration docs, language packs, refs.

Usage: python3 scripts/skills/validate_024_pack.py [--root .]
Exit 0 READY / 1 BLOCKED. Stdlib-only.
"""
import argparse, json, pathlib, re, sys

FRAMEWORKS = ["ios-swift-swiftui", "ios-uikit-objc", "android-kotlin-compose", "android-views-legacy",
              "kmp-compose-multiplatform", "flutter-dart", "react-native-typescript", "dotnet-maui", "ionic-capacitor"]
SECTIONS = ["## When to choose", "## When NOT to choose", "## Project scaffold", "## Architecture pattern",
            "## State management", "## Navigation", "## Networking", "## Local storage",
            "## Dependency injection", "## Testing", "## Security", "## CI/CD", "## Store release"]
LANGS = ["swift", "kotlin", "dart", "typescript", "objective-c", "csharp"]
INTEGRATION = ["decision-matrix.md", "interop-contracts.md", "shared-code-rules.md", "consistency.md",
               "compatibility-matrix.json", "dependency-map.json", "README.md"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = pathlib.Path(args.root)
    findings = []
    for slug in FRAMEWORKS:
        p = root / "references/frameworks" / f"{slug}.md"
        if not p.exists():
            findings.append(f"framework module missing: {slug}"); continue
        text = p.read_text(errors="ignore")
        for sec in SECTIONS:
            if sec not in text:
                findings.append(f"{slug}: missing section {sec}")
    for name in INTEGRATION:
        if not (root / "references/integration" / name).exists():
            findings.append(f"integration doc missing: {name}")
    compat_p = root / "references/integration/compatibility-matrix.json"
    if compat_p.exists():
        try:
            compat = json.loads(compat_p.read_text())
            rows = compat.get("rows") or []
            if len(rows) < 9: findings.append(f"compatibility rows {len(rows)} < 9")
            for r in rows:
                for k in ("framework", "language", "build_tool"):
                    if not r.get(k): findings.append(f"compat row missing {k}: {r.get('framework')}")
        except Exception as e:
            findings.append(f"compatibility-matrix.json invalid: {e}")
    for lang in LANGS:
        base = root / "languages" / lang
        for rel in ["versions.json", "README.md", "scripts/verify-env.py", "scripts/bootstrap.sh", "scripts/bootstrap.ps1"]:
            if not (base / rel).exists():
                findings.append(f"{lang}: missing {rel}")
        samples = list((base / "samples").glob("probe.*")) if (base / "samples").exists() else []
        if not samples: findings.append(f"{lang}: missing samples/probe.*")
        vj = base / "versions.json"
        if vj.exists():
            try:
                v = json.loads(vj.read_text())
                for k in ("language", "package_manager"):
                    if not (v.get("pinned") or {}).get(k):
                        findings.append(f"{lang}: versions.json missing pinned.{k}")
            except Exception as e:
                findings.append(f"{lang}: versions.json invalid {e}")
        # verify-env must compile
        ve = base / "scripts/verify-env.py"
        if ve.exists():
            import py_compile
            try: py_compile.compile(str(ve), doraise=True)
            except Exception as e: findings.append(f"{lang}: verify-env compile error {e}")
    # root SKILL.md length + routing
    sk = root / "SKILL.md"
    if sk.exists():
        lines = len(sk.read_text(errors="ignore").splitlines())
        if lines > 500: findings.append(f"SKILL.md {lines} lines > 500 (must stay a router)")
        text = sk.read_text(errors="ignore")
        for needle in ["references/frameworks/", "references/integration/", "languages/"]:
            if needle not in text: findings.append(f"SKILL.md missing routing to {needle}")
    verdict = "BLOCKED" if findings else "READY"
    print(json.dumps({"verdict": verdict, "frameworks": len(FRAMEWORKS), "languages": len(LANGS),
                      "findings": findings}, indent=1))
    return 1 if findings else 0

if __name__ == "__main__":
    sys.exit(main())
