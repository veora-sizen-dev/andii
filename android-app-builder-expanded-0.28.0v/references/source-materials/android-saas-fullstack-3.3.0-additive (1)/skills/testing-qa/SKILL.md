---
name: testing-qa
description: Run regression, security, placeholder, routing, Android and release-quality checks. Use after each vertical slice and before packaging.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# testing-qa

Run the original validator first, then `scripts/validate_expansion.py` and `engines/quality_gate.py`. Classify results PASS, FAIL, BLOCKED, NOT RUN or UNVERIFIED with command and exit code.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
