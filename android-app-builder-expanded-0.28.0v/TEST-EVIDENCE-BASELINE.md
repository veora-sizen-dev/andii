# Test Evidence Baseline

## Fresh checks run in this session

| Check | Result | Evidence |
|---|---|---|
| Archive SHA-256 | PASS | `ee102ce7fa5fa11750585d2bdc2908bd09dc5fa55554427f0a577e5cb2e1a3ca` |
| Safe archive ingest | PASS | converter `scripts/ingest.py`; no traversal notes |
| Static project map | PASS | 3,796 files mapped before baseline artifacts |
| Baseline hash inventory | PASS | `baseline-manifest.json`; 3,798 extracted files including analysis artifacts in the copied source tree |
| Duplicate detection | PASS | `references/duplicate-map.json`; 6 exact groups |
| Dependency/license/version discovery | PASS | focused JSON indexes |
| Skill metadata validation | PASS | `/home/ubuntu/skills/skill-creator/scripts/quick_validate.py --path .../expanded/android-app-builder` was run on the pre-expansion extracted tree; the added files are valid JSON/Markdown by construction but the full validator should be rerun after any SKILL.md modification |
| Converter package validation | FAIL/WARNING | Existing skill omitted top-level `manifest.json`; this expansion adds one and records full baseline hashes |

## Inherited evidence, not re-executed

The package reports UI/UX evidence including 42 JVM tests, screenshot checks, lint results, generated-theme contrast checks, and scaffolded feature tests. It also reports backend evidence including 55/55 Vitest tests, TypeScript build, npm audit, RLS tests, Keycloak runtime checks, JWT conformance, API/policy lint, repository evidence verification, and pack validation. These are retained as historical evidence and are not represented as fresh results from this intake environment.

## Environment limits

No `gradle`, `adb`, Android SDK, `sdkmanager`, or `kotlinc` executable was available in the sandbox probe. Java was available. Node/npm were not used. No uploaded project code or scripts were executed. Consequently, no build, dependency resolution, emulator, device, backend runtime, or host integration claim is upgraded to “freshly tested.”

## Reproducible next verification commands

Run from the skill root only after a named checkpoint and only in an environment that explicitly supplies the required SDK/dependencies:

```bash
python3 scripts/ui_ux/validate_pack.py --strict
python3 scripts/backend/validate_backend_pack.py --strict
python3 -m pytest tests/backend
```

For the reference Android app, use the project’s documented Gradle wrapper/tasks after verifying that the SDK and network policy permit them. For host compatibility, install each host in an isolated test fixture and record discovery, loading, one representative Android task, and permission behavior in a new evidence file; do not infer success from documentation alone.
