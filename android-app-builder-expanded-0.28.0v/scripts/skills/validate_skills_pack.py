#!/usr/bin/env python3
"""Validate the skills sub-package (49 base + cycle additions), template sections, config/engine/tests.

Usage: python3 scripts/skills/validate_skills_pack.py [--skill-root .]
Exit 0 = READY, 1 = BLOCKED with findings. Offline, stdlib-only (PyYAML optional).
"""
import argparse, json, pathlib, re, sys

REQUIRED_SECTIONS = ["## Purpose", "## Inputs / Outputs", "## Prerequisites", "## Steps",
                     "## Success criteria", "## Failure modes", "## Dependencies", "## Example",
                     "## Test / dry-run", "## Integration"]
EXPECTED = {
 "A-01":"product-brief-to-prd","A-02":"platform-strategy-decider","A-03":"roadmap-milestone-planner",
 "A-04":"requirements-traceability","A-05":"risk-threat-modeler","A-06":"estimation-scope-cutter",
 "B-01":"api-contract-first-designer","B-02":"kmp-shared-module-scaffolder","B-03":"ios-swiftui-module-scaffolder",
 "B-04":"android-feature-module-scaffolder","B-05":"module-boundary-enforcer","B-06":"data-model-sync-designer",
 "B-07":"auth-session-bridge","C-01":"gradle-build-runner","C-02":"xcode-build-runner","C-03":"codegen-pipeline",
 "C-04":"artifact-packager","C-05":"dependency-vulnerability-scanner","C-06":"sdk-upgrade-migrator",
 "D-01":"android-test-runner","D-02":"ios-test-runner","D-03":"contract-test-runner","D-04":"shared-test-vectors",
 "D-05":"snapshot-visual-regression","D-06":"lint-format-gate","D-07":"performance-benchmark-runner",
 "D-08":"coverage-quality-gate","E-01":"mobile-hardening-checker","E-02":"secrets-scanner",
 "E-03":"privacy-manifest-generator","E-04":"sast-dast-orchestrator","E-05":"passkey-biometric-flows",
 "E-06":"secure-storage-bridge","E-07":"dependency-license-clearance","F-01":"store-release-lanes",
 "F-02":"signing-key-manager","F-03":"ci-pipeline-builder","F-04":"backend-deploy-promoter",
 "F-05":"release-notes-changelog","F-06":"rollout-experiment-manager","G-01":"crash-analytics-instrumentation",
 "G-02":"feature-flag-client","G-03":"push-notification-coordinator","G-04":"observability-slo-alerts",
 "G-05":"ab-test-experimentation",
 "P-24-01":"flutter-project-scaffolder",
 "P-24-02":"rn-project-scaffolder",
 "P-24-03":"framework-picker-wizard",
 "P-24-04":"migration-path-planner",
 "P-24-05":"store-compliance-checker",
 "P-24-06":"platform-channel-designer",
 "P-24-07":"kmp-export-surface-freezer",
 "P-24-08":"design-token-pipeline",
 "P-24-09":"localization-pipeline",
 "P-24-10":"swift-kotlin-bridge-auditor",
 "P-24-11":"backend-for-frontend-composer",
 "P-24-12":"flutter-build-runner",
 "P-24-13":"rn-build-runner",
 "P-24-14":"mono-repo-orchestrator",
 "P-24-15":"swift-format-lint-live",
 "P-24-16":"dart-analyze-gate",
 "P-24-17":"flutter-test-runner",
 "P-24-18":"rn-test-runner",
 "P-24-19":"golden-snapshot-multi",
 "P-24-20":"a11y-audit-multi",
 "P-24-21":"device-matrix-planner",
 "P-24-22":"pinning-multiplatform",
 "P-24-23":"secure-storage-adapters",
 "P-24-24":"webview-hardening-kit",
 "P-24-25":"plugin-supply-chain-auditor",
 "P-24-26":"entitlement-billing-verifier",
 "P-24-27":"flutter-release-lanes",
 "P-24-28":"eas-release-lanes",
 "P-24-29":"mawi-capacitor-lanes",
 "P-24-30":"ota-update-governance",
 "X-01":"android-hilt-di-wiring",
 "X-02":"android-data-layer-designer",
 "X-03":"android-release-performance",
 "X-04":"android-version-compat-matrix",
 "X-05":"ios-swift-concurrency-auditor",
 "X-06":"ios-privacy-storage-release",
 "X-07":"ios-storekit-entitlement-designer",
 "X-08":"hybrid-framework-decision-recorder",
 "X-09":"kmp-shared-core-designer",
 "X-10":"saas-multitenancy-rbac-designer",
 "X-11":"saas-billing-stripe-designer",
 "X-12":"saas-api-versioning-i18n",
 "X-13":"saas-privacy-gdpr-180707",
 "X-14":"saas-backup-observability",
 "X-15":"shared-cicd-security-release",
 "Y-01":"dotnet-maui-scaffolder",
 "Y-02":"capacitor-scaffolder","H-01":"platform-parity-checker","H-02":"deep-link-universal-link",
 "H-03":"hybrid-web-shell-coordinator","H-04":"offline-sync-conflict-coordinator",
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill-root", default=".")
    args = ap.parse_args()
    root = pathlib.Path(args.skill_root)
    findings = []
    found = {}
    for skill_md in sorted(root.glob("skills/*/*/SKILL.md")):
        folder = skill_md.parent
        text = skill_md.read_text(errors="ignore")
        m = re.search(r"^name:\s*(\S+)", text, re.M)
        name = m.group(1) if m else folder.name
        found[name] = folder
        for sec in REQUIRED_SECTIONS:
            if sec not in text:
                findings.append(f"{name}: missing section {sec}")
        cfgp = folder / "scripts" / "config.json"
        runp = folder / "scripts" / "run.py"
        if not cfgp.exists(): findings.append(f"{name}: missing scripts/config.json")
        if not runp.exists(): findings.append(f"{name}: missing scripts/run.py")
        else:
            import py_compile
            try: py_compile.compile(str(runp), doraise=True)
            except Exception as e: findings.append(f"{name}: run.py compile error {e}")
        testp = root / "tests" / "skills" / folder.parent.name / f"test_{name.replace('-','_')}.py"
        if not testp.exists(): findings.append(f"{name}: missing test {testp}")
    for sid, name in EXPECTED.items():
        if name not in found:
            findings.append(f"{sid} {name}: folder missing")
    extra = set(found) - set(EXPECTED.values())
    for name in sorted(extra):
        findings.append(f"unexpected skill folder: {name}")
    # INDEX + dependency map presence
    for rel in ["skills/INDEX.md", "references/skill-dependency-map.json", "references/skill-dependency-map.md",
                "evals/skills-0.23.0/cases.json"]:
        if not (root / rel).exists():
            findings.append(f"missing {rel}")
    verdict = "BLOCKED" if findings else "READY"
    print(json.dumps({"verdict": verdict, "skills_found": len(found),
                      "expected": len(EXPECTED), "findings": findings}, indent=1))
    return 1 if findings else 0

if __name__ == "__main__":
    sys.exit(main())
