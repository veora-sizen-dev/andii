#!/usr/bin/env python3
"""Verify the pinned repository evidence manifest against local clones.

Checks each manifest entry for:
  * repository directory exists;
  * HEAD equals the pinned commit;
  * license file exists and contains the expected license text;
  * every evidence path exists (file or directory).

Usage:
    python3 verify_repository_evidence.py \
      --manifest references/backend/repositories/evidence.json \
      --repos-root /home/ubuntu/work/repos \
      [--json-out evidence.json] [--allow-missing]

Exit 0 only when every check passes (or missing repos are allowed and reported).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def git_head(repo: Path) -> str | None:
    try:
        return subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True, timeout=20,
        ).stdout.strip()
    except (subprocess.SubprocessError, FileNotFoundError):
        return None


def verify_entry(entry: dict, repos_root: Path) -> dict:
    name = entry.get("name", "?")
    repo = repos_root / name
    result = {"name": name, "repo": str(repo), "checks": [], "ok": True}

    def add(check: str, ok: bool, detail: str):
        result["checks"].append({"check": check, "ok": ok, "detail": detail})
        if not ok:
            result["ok"] = False

    if not repo.is_dir():
        add("directory", False, "missing clone")
        return result
    add("directory", True, "present")

    head = git_head(repo)
    expected = entry.get("commit", "")
    add("commit", head == expected, f"HEAD={head} expected={expected}")

    license_file = repo / entry.get("licenseFile", "LICENSE")
    if license_file.is_file():
        text = license_file.read_text(encoding="utf-8", errors="replace")
        needle = entry.get("licenseNeedle", "")
        add("license-file", True, str(license_file.name))
        add("license-text", needle.lower() in text.lower(), f"needle={needle!r}")
    else:
        add("license-file", False, f"missing {license_file}")

    for relative in entry.get("evidencePaths", []):
        path = repo / relative
        add(f"evidence:{relative}", path.exists(), "exists" if path.exists() else "missing")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--repos-root", required=True, type=Path)
    parser.add_argument("--json-out", type=Path)
    parser.add_argument("--allow-missing", action="store_true", help="do not fail when a clone is absent")
    args = parser.parse_args(argv)

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    entries = manifest.get("repositories", [])
    results = [verify_entry(entry, args.repos_root) for entry in entries]
    missing = [r for r in results if any(c["check"] == "directory" and not c["ok"] for c in r["checks"])]
    failed = [r for r in results if not r["ok"] and r not in missing]
    report = {
        "manifest": str(args.manifest),
        "reposRoot": str(args.repos_root),
        "summary": {
            "repositories": len(results),
            "passed": len(results) - len(failed) - (0 if args.allow_missing else len(missing)),
            "failed": len(failed) + (0 if args.allow_missing else len(missing)),
            "missing": len(missing),
        },
        "results": results,
    }
    text = json.dumps(report, indent=2) + "\n"
    if args.json_out:
        args.json_out.write_text(text, encoding="utf-8")
    print(text, end="")

    if failed:
        return 1
    if missing and not args.allow_missing:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
