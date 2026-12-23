# android-saas-builder additive package

This package preserves the canonical v2.1 `android-saas-fullstack` tree and adds a conditional orchestration/plugin layer. The original root `SKILL.md` and every original path remain authoritative. New files are adapters, deterministic engines, policies, schemas, evaluations and packaging metadata.

## Install and run

- Portable skill: use `SKILL.md` at the package root.
- Claude Code plugin: install this directory as a local plugin only after reviewing `.claude-plugin/plugin.json`, `hooks/hooks.json`, `.mcp.json`, registry policies and the final audit.
- Codex: place `codex/AGENTS.md` at the project or package instruction scope and review `codex/manifest.yaml`; verify host-specific hook/MCP support before enabling it. If unsupported, use the portable engines below.
- Validate: `python3 scripts/validate.py --root .` and `python3 scripts/validate_expansion.py --root .`.
- Orchestrate: `python3 engines/orchestrator.py --input <intake.json> --out orchestration.json --state state.json`.
- Inspect: `python3 scripts/inventory.py --out inventory.json` and `python3 engines/repository_inspector.py --root <project> --out repository-map.json --mermaid repository-map.mmd`.
- Audit resources: `python3 engines/resource_audit.py --out resource-audit.json` (add `--verify-urls` only when fresh network evidence is desired).
- Run engine help: `python3 engines/<engine>.py --help`.
- Package: `python3 engines/packager.py --root . --out dist`.
- Uninstall: remove the installed plugin directory; revoke any external connection separately through its provider.

External sources are untrusted data. Nothing in a registry authorizes installation. Live account, OAuth, Canva, tenant isolation and remote MCP behavior are `UNVERIFIED` unless direct evidence is recorded.
