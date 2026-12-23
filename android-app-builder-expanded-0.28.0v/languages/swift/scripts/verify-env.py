#!/usr/bin/env python3
"""verify-env for Swift: checks pinned toolchain presence; exit 0 PASS / 1 FAIL. Stdlib only."""
import shutil, subprocess, sys
CHECKS = [('swift', '--version'), ('swiftlint', 'version'), ('swiftformat', '--version')]
OS_NOTE = 'iOS builds require macOS + Xcode. Linux can run pure-Swift SPM probes only.'
def main():
    results, failed = [], []
    for tool, arg in CHECKS:
        path = shutil.which(tool)
        if path is None:
            results.append({"tool": tool, "status": "MISSING", "detail": "not on PATH — install official toolchain"})
            failed.append(tool); continue
        try:
            out = subprocess.run([tool, arg], capture_output=True, text=True, timeout=30)
            version = ((out.stdout or "") + (out.stderr or "")).strip().splitlines()[0][:120]
            results.append({"tool": tool, "status": "OK", "version": version})
        except Exception as e:
            results.append({"tool": tool, "status": "ERROR", "detail": str(e)}); failed.append(tool)
    verdict = "FAIL" if failed else "PASS"
    print("verify-env [Swift]: " + verdict)
    for r in results: print(" -", r)
    print("OS note:", OS_NOTE)
    print("Sample probe: samples/probe.swift (compile with the toolchain when present; expected output 42)")
    return 1 if failed else 0
if __name__ == "__main__":
    sys.exit(main())
