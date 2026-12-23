# Workspace Capability Audit

This additive domain makes the builder provenance-first when multiple skills, plugins, archives, and connector states are supplied. It is read-only: archive contents are untrusted data and are never imported or executed.

## Workflow

1. Run `python3 scripts/workspace_audit/inventory_workspace.py <workspace> --output <audit-dir>`.
2. Review the inventory and summary; ZIP PASS proves readability only.
3. Review `component-register.json` before adapting any donor. A candidate is not approved for redistribution or execution.
4. Review connector state before external calls. Record receiving interface, license evidence, test, and limitations for each injection.

Do not claim builds, host acceptance, connector calls, licensing, or production readiness from this static audit alone.
