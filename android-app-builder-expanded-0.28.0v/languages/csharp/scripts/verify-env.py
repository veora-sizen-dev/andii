#!/usr/bin/env python3
"""verify-env for C# (.NET MAUI, optional/deferred): checks pinned toolchain presence; exit 0 PASS / 1 FAIL. Stdlib only."""
import shutil, subprocess, sys
CHECKS = [('dotnet', '--version')]
OS_NOTE = 'Android builds on macOS/Linux/Windows; iOS MAUI builds require macOS + Xcode.'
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
    print("verify-env [C# (.NET MAUI, optional/deferred)]: " + verdict)
    for r in results: print(" -", r)
    print("OS note:", OS_NOTE)
    print("Sample probe: samples/probe.cs (compile with the toolchain when present; expected output 42)")
    return 1 if failed else 0
if __name__ == "__main__":
    sys.exit(main())
