# 1. Validation Report — 0.24.0v (2026-12-23)

## 1.1 Tested here (Linux sandbox, this session)
- `python3 scripts/skills/validate_024_pack.py` → `READY`, frameworks 9, languages 6, findings [].
- `python3 scripts/skills/validate_skills_pack.py` → `READY`, skills_found 49/49 (0.23 regression gate).
- `pytest tests/skills024 tests/skills -q` → **138 passed** (6 new 0.24 tests + 132 existing).
- TypeScript: `verify-env.py` **PASS** (node v22.23.4 OK, npm 10.9.9 OK, tsc Version 6.0.3 OK);
  probe `node --experimental-strip-types languages/typescript/samples/probe.ts` → `42`.
  Fix applied: verifier now uses proper argument lists and fails on non-zero exit
  (previous `npx "tsc --version"` single-argument bug reported OK spuriously).
- Kotlin: probe compiled and ran with a temporary downloaded Kotlin 2.0.20 compiler → `42`
  (compiler not bundled, deleted after; `verify-env.py` honestly FAILs without kotlinc/gradle on PATH,
  java 21.0.13.1 detected OK).
- Preservation: 4,289/4,296 baseline files byte-identical; 7 changed (declared continuity, §2);
  0 missing; 69 new content files (72 incl. 3 `.pytest_cache` artefacts excluded from package).

## 1.2 Could not be tested here (unverified-live, honest boundary)
- Swift/SwiftUI, UIKit/Obj-C, Flutter/Dart, C#/MAUI: toolchains absent on this Linux sandbox;
  each `verify-env.py` FAILs with `MISSING` + reason (exit 1) — by design, no fake PASS.
- iOS builds require macOS + Xcode (unavailable here); Android Gradle builds require kotlinc/Gradle + Android SDK.
- Acceptance criterion "every stack scaffold builds + passes one sample test" is therefore
  **partially met**: TypeScript ✓, Kotlin probe ✓ (temp compiler); Swift/Dart/Obj-C/C# scaffolds
  are documented with probes but **unverified-live** until run on a machine with those toolchains.
- MAUI/Capacitor are secondary/deferred per brief: modules + lanes proposed (P-24-29), not scaffold-verified.

## 1.3 References
- All path-like references in root `SKILL.md` resolve (3 broken refs fixed; bare names resolve
  within owning skill folders; 49/49 per-skill `scripts/run.py` present).
