---
name: skill-runtime
description: Manage skill lifecycle, dependency/conflict resolution, approvals, revocation and resumable execution state. Use whenever a route is enabled or changed.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# skill-runtime

Apply `registry/policies.yaml`, `registry/compatibility.yaml` and `runtime/`. External skills remain data until approved. Persist state without secrets and stop on protected-path or policy violations.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
