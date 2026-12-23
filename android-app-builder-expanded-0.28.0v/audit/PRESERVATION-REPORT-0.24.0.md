# 1. Preservation Report — 0.23.0v → 0.24.0v

Baseline: 4,296 files hashed (SHA-256) from the verified 0.23.0v source before any 0.24 edits.

| Outcome | Count |
|---|---|
| Byte-identical | 4,289 |
| Changed (declared continuity only) | 7 |
| Missing | 0 |
| New files added | 69 content files (+3 `.pytest_cache` artefacts excluded from package) |

## 1.1 Changed files (declared continuity edits only)
- `SKILL.md` — 3 broken-ref fixes + 0.24 router section (205 lines, still a router).
- `CHANGELOG.md`, `EVOLUTION.md`, `CHECKPOINT.md`, `HANDOFF.md`, `CAPABILITY_REGISTRY.md`, `manifest.json` — version/continuity updates.

No 0.23 skill, template, asset, eval, or fixture was modified or deleted. Expansion is additive:
`references/frameworks/` (10), `references/integration/` (7), `languages/` (52), validator + tests,
capability proposal, and these audit files.
