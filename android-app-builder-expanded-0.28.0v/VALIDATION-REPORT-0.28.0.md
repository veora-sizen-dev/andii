# 1. Validation Report — 0.28.0v (Deferred-Tier Scaffolders, 2026-12-23)

## 1.1 Tested here
- `validate_skills_pack.py` READY (96/96). `validate_024_pack.py` READY (9 frameworks, 6 languages).
- Explicit-file run: `pytest $(find tests -name 'test_*.py' | sort) -q` -> **386 passed** (113 test files, incl. 6 new Y-axis tests + fixed C-04 fixture).
- Directory collection anomaly: `pytest tests/skills tests/skills024` collects only 258 in this sandbox while per-directory sums and explicit files give 386. Recorded honestly; explicit-file run is the acceptance evidence. Pre-existing C-04 placeholder-fixture failure was found this way and fixed (test only, skill unchanged).
- Preservation vs 0.27 baseline (4,626 files): 0 missing. Changed = shared engine (additive Y generators propagated), validator, INDEX, depmap, language pins, evolution/audit docs, C-04 test fixture.
- Frontmatter: SKILL.md <500 lines, description <=1024 chars, name `android-app-builder-expanded`.

## 1.2 Not tested (honest boundary)
- Live MAUI/Capacitor builds: **Not tested** — dotnet SDK absent; iOS targets need macOS+Xcode.
- iOS/Android/Flutter live builds: dry-run verified only (no Xcode/Android SDK/Flutter SDK here).
- Capacitor 9.x / .NET 11 pins: review-only, not integrated.
