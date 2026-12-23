# Acceptance Rubric — 0.23.0v

- PASS: `validate_skills_pack.py` READY (49/49 folders, all template sections, compile-clean run.py, tests present); new suite 132/132; existing suite 85/85; package quick-validates and extracts cleanly; inherited 0.22 members preserved byte-for-byte except declared continuity files.
- UNVERIFIED-LIVE: Gradle/Xcode compilation, device/instrumented tests, store uploads, backend promotion, macOS Swift compilation (sandbox has no Xcode/JDK-guaranteed toolchain or store credentials). Runners must report unverified-live, never pass.
- BLOCK: any skill folder missing sections/tests; any negative-control fixture returning READY; undeclared inherited change; private key material in package.
