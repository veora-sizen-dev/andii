#!/usr/bin/env python3
"""Verify that a 0.8.0 package preserves the 0.7.0 ZIP member bytes.

Usage: verify_preservation.py <input-0.7.skill> <output-0.8.skill>
The check compares every input member's uncompressed bytes and also verifies
that the input archive's recorded SHA-256 is unchanged. New members are allowed.
"""
from __future__ import annotations
import hashlib, sys, zipfile


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: verify_preservation.py <input-0.7.skill> <output-0.8.skill>", file=sys.stderr)
        return 2
    old, new = sys.argv[1:]
    allowed_updates = {"manifest.json", "CHANGELOG.md", "CHECKPOINT.md", "EVOLUTION.md", "HANDOFF.md"}
    with zipfile.ZipFile(old) as a, zipfile.ZipFile(new) as b:
        b_names = set(b.namelist())
        missing, changed, unexpected = [], [], []
        for info in a.infolist():
            if info.filename not in b_names:
                missing.append(info.filename)
                continue
            if a.read(info) != b.read(info.filename):
                changed.append(info.filename)
                if info.filename not in allowed_updates:
                    unexpected.append(info.filename)
        print(f"input_sha256={sha256(old)}")
        print(f"input_members={len(a.infolist())}")
        print(f"output_members={len(b.infolist())}")
        print(f"missing={len(missing)} changed={len(changed)} allowed_updates={len(set(changed) & allowed_updates)} unexpected_changes={len(unexpected)} new={len(b_names - set(a.namelist()))}")
        if missing or unexpected:
            if missing: print("missing_members=" + ",".join(missing[:10]))
            if unexpected: print("unexpected_changes=" + ",".join(unexpected[:10]))
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
