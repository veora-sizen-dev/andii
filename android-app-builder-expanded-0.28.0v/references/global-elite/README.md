# Global Elite Tool

The Global Elite Tool is a read-only capability graph and execution planner for the entire workspace. It treats archives and source files as untrusted data: it hashes and reads metadata, enumerates ZIP members, extracts bounded text hints, classifies capabilities, and proposes composable recipes. It never imports, executes, installs, or dynamically loads workspace content.

## Commands

```bash
python3 scripts/global_elite/global_elite_tool.py inventory /path/to/workspace --output /tmp/global-elite.json
python3 scripts/global_elite/global_elite_tool.py query /tmp/global-elite.json android backend testing
python3 scripts/global_elite/global_elite_tool.py plan /tmp/global-elite.json --goal "secure Android AI SaaS release lab"
```

The graph contains every ordinary workspace file as a node and every readable archive member in archive records. Recipes are proposals, not proof of compatibility, license clearance, live integration, or production readiness. Review source licenses, versions, interfaces, secrets, and focused tests before adopting a recipe.
