---
name: connectors
description: Route MCP and external connector discovery, OAuth, scopes, health checks, sync and revocation. Use when a provider integration is requested.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# connectors

Load only the selected connector profile. Show scopes and workspace binding, require approval, and provide a manual fallback when host capability is unavailable.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
