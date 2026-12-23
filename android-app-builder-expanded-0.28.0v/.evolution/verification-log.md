# 1. Verification Log (append-only)

## Cycle 1 — 0.25.0v (2026-12-23)
- Integrity (before): 0.24 validators READY (49 skills, 9 frameworks, 6 languages); baseline hashes captured (4,371 files).
- New-skill tests: 45/45 pass (15 skills × happy/negative/help) after fixes: engine propagated to new folders, scorer dispatch wired, two fixtures corrected to genuinely-happy inputs.
- Full regression: see VALIDATION-REPORT-0.25.0.md (pytest tests/skills + tests/skills024; both validators).
- Language verify-env: TypeScript PASS; Swift/Dart/Obj-C/C# honest FAIL-MISSING (toolchains absent); Kotlin partial (java OK, kotlinc/gradle missing) — unchanged from 0.24, by design.
- Untestable-live here: flutter/swiftlint binary execution (dry-run verified; live preflight BLOCKED path exercised by design), iOS builds (macOS+Xcode required).

## Cycle 2 — 0.26.0v (2026-12-23)
- Integrity (before): 0.25 validators READY (64 skills); baseline hashes captured (4,457 files).
- New-skill tests: 45/45 pass first run (15 skills x happy/negative/help).
- Full regression: see VALIDATION-REPORT-0.26.0.md (expect 219 tests; both validators READY at 79 skills).
- Untestable-live here: dart/flutter/rn binary execution (dry-run verified; live preflight BLOCKED by design), iOS builds (macOS+Xcode).

## Cycle 3 — 0.27.0v (2026-12-23)
- Integrity (before): 0.26 validators READY (79 skills); baseline hashes captured (4,537 files); Phase 1 audit + gap matrix written.
- Research: official docs verified 2026-12-23 (Kotlin 2.4.20, Compose 1.13, AGP 9.1, Flutter 3.50.4, RN 0.87/0.88, Firebase BoM 35.3.0, Supabase CLI v3.8.0, Swift 6.4, OWASP MASVS 2.1.0) — SOURCES.md.
- New-skill tests: 45/45 pass (after one fixture fix on X-02). Full regression + package verification: see VALIDATION-REPORT-0.27.0.md.
- Axis sample builds: Android axis sample via X-04 compat check + X-02/X-03 plan generators (dry-run, no Gradle/Android SDK here); iOS axis = Not tested live (macOS+Xcode required); Hybrid/SaaS/Shared samples exercised through their generators/validators.

## Cycle 4 — 0.28.0v (2026-12-23)
- Baseline: 4,626 files hashed from verified 0.27.0v; validators READY (94 skills) before changes.
- Research: .NET releases-index JSON (10.0 LTS SDK 10.0.405; 9/8 EOL), Capacitor releases (8.7.2 Latest; 9.2.1 line), MIT licenses confirmed.
- New tests: 6/6 pass after one engine-ordering fix (generators must precede GEN table). Full regression: see VALIDATION-REPORT-0.28.0.md.
- Live builds: dotnet absent, macOS/Xcode absent → MAUI/Capacitor/iOS live = Not tested (dry-run plans only).
