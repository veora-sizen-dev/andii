---
name: orchestrator
description: Route approved Android SaaS work across the canonical skill tree. Use for new product requests, replanning, checkpointing and gated execution.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# orchestrator

Read the root `SKILL.md` first. Use `engines/router.py` after a project specification exists. Select only relevant routes; preserve original paths; require approval before privileged actions; emit a plan and stop on missing approval or failing gates.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
