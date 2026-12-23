---
name: plugin-manager
description: Review, install, update and revoke plugins or MCP connectors under explicit approval. Use when a plugin or external server is proposed.
license: See the package license records.
compatibility: Portable skill and Claude Code plugin adapter.
metadata:
  role: additive-adapter
  canonical_root: ../..
---

# plugin-manager

Show source, version, license, permissions, audit, risks and requested scopes before installation. Keep `.mcp.json` secret-free and disabled by default.

## Required output
Return the selected scope, inputs used, files read or changed, evidence commands, result classification and next action. Never claim an external or live integration succeeded without direct evidence.
