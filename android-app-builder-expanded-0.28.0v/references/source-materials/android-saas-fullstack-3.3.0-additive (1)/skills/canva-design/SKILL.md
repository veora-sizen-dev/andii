---
name: canva-design
description: Route Canva design creation, inspection, editing, commit and export through an approved per-user Canva connector. Use when the user explicitly requests Canva.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# canva-design

Use `references/canva-connector.md` and the connector profile. Require individual OAuth and workspace ownership. Live Canva execution is UNVERIFIED until direct tests pass; use the documented manual fallback otherwise.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
