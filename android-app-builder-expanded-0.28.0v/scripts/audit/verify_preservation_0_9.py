#!/usr/bin/env python3
"""Verify additive 0.9.0 packaging against the uploaded 0.8.0 ZIP."""
from __future__ import annotations
import hashlib, sys, zipfile

ALLOWED_UPDATED = {"manifest.json", "CHANGELOG.md", "CHECKPOINT.md", "EVOLUTION.md", "HANDOFF.md"}

def digest(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main() -> int:
    if len(sys.argv) != 3:
        print("usage: verify_preservation_0_9.py <input-0.8.skill> <output-0.9.skill>", file=sys.stderr)
        return 2
    old, new = sys.argv[1:]
    with zipfile.ZipFile(old) as a, zipfile.ZipFile(new) as b:
        old_names, new_names = set(a.namelist()), set(b.namelist())
        missing, changed, unexpected = [], [], []
        for info in a.infolist():
            if info.filename not in new_names:
                missing.append(info.filename)
            elif a.read(info) != b.read(info.filename):
                changed.append(info.filename)
                if info.filename not in ALLOWED_UPDATED:
                    unexpected.append(info.filename)
        print(f"input_sha256={digest(old)}")
        print(f"input_members={len(a.infolist())} output_members={len(b.infolist())}")
        print(f"missing={len(missing)} changed={len(changed)} unexpected_changes={len(unexpected)} new={len(new_names-old_names)}")
        if missing or unexpected:
            if missing: print("missing_members=" + ",".join(missing[:10]))
            if unexpected: print("unexpected_changes=" + ",".join(unexpected[:10]))
            return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
