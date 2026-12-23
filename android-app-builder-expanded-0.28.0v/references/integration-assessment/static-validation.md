# Static validation record

**Date:** 2026-12-12  
**Branch:** `assessment/integration-registry-2026-12-12`

## Checks run

| Check | Result |
|---|---|
| Parse `integration-registry.json` with Python `json.loads` | PASS |
| Confirm six source records and ranked plan 1–6 | PASS |
| Confirm seven license-risk records and 22 acceptance-test IDs | PASS |
| Confirm all six source-report paths resolve | PASS |
| Confirm nine assessment artifacts are present and non-empty | PASS |
| Confirm all 3,798 baseline paths still exist | PASS |
| Compare baseline hashes for implementation/source/skill/test paths | PASS; no mismatch |
| Confirm assessment directory contains only Markdown/JSON metadata | PASS |
| Confirm Cycle 005 is appended to `EVOLUTION.md` | PASS |

## Preservation limitation

The baseline manifest currently reports three continuity-file hash mismatches: `CHANGELOG.md`, `EVOLUTION.md`, and `VALIDATION-REPORT.md`. These are additive artifacts from earlier work and are outside the Android implementation/source/skill/test classes. They were not rewritten in this cycle; `EVOLUTION.md` was appended with Cycle 005 as explicitly requested. The baseline manifest should be refreshed in a future provenance-maintenance cycle rather than silently treating those stale hashes as current evidence.

## Explicitly not run

No upstream clone, installer, package manager, build, test suite, MCP server, CLI, workflow, binary, dependency installation, Android SDK/device operation, model call, or external endpoint was executed. Commands in the registry are descriptive only.
