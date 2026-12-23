---
name: find-skills
description: Discover and vet external skills without installing them. Use when the requested capability is not covered by the canonical package.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# find-skills

Use the preserved vendor copy and `engines/skill_resolver.py`. Require direct path, license, pinned ref, checksum, risk and review status. Keep unreviewed sources quarantined.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
