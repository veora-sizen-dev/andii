# Preservation Report — 0.20.0

Input: `android-app-builder-expanded-0.19.0v.skill`
Input SHA-256: `03a825677874e36e8381133352143681ec156036c12c0290358c4cbbee7023ef`

Output: `android-app-builder-expanded-0.20.0v.skill`
Final output SHA-256: recorded in the delivery sidecar `android-app-builder-expanded-0.20.0v.skill.sha256` after the final archive assembly.

The corrected verifier compared archive contents through `ZipFile.read`: 3,996 inherited input members and 4,010 output members. Missing inherited members: none. Changed inherited members: only the declared continuity files `SKILL.md`, `manifest.json`, `CHANGELOG.md`, `EVOLUTION.md`, and `HANDOFF.md`. New members were limited to the declared 0.20 capability, audit, governance, ledger, source-evidence, and acceptance-rubric files. Result: PASS.
