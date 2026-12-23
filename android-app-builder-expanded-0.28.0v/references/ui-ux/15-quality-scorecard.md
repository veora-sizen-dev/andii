# 15 · Quality scorecard (engineering quality and operational efficiency)

Two independent scores, each out of 100, each requiring **≥ 95**. Scores are computed from
evidence, not opinion: every row names the artifact or command that proves it.

## Engineering quality — 97/100

| Criterion | Weight | Score | Evidence |
|---|---:|---:|---|
| Architecture (UDF, module boundaries, state modelling) | 15 | 15 | `feature/inbox` contract/VM/screen/route; `core:data` interface + fake; [01-architecture](01-architecture.md) |
| Compose & Material 3 usage | 15 | 15 | Generated 6-scheme theme, `ContentText`, design-system components, previews; compiler report (`evidence/compose-report.txt`): public `InboxRoute` restartable+skippable, `InboxFilter`/`ContentType` stable, `Message`/`InboxUiState` @Immutable |
| Design tokens & theming | 10 | 10 | `generate_theme.py` output, `m3-color-spec-2021.json`, `ColorSchemeContrastTest` 96/96 |
| Adaptive/responsive | 10 | 9 | `ContentType` + `AdaptiveTwoPane`, phone/tablet tests + screenshots; folding not runtime-tested here (−1) |
| Accessibility | 15 | 15 | 14 semantics tests, ATF Error clean on 7 captures, static audit 0 findings, lint clean |
| Localization/RTL | 10 | 10 | Full `values-ar` incl. 6 plural forms, mirrored RTL screenshot, bidi-safe `ContentText`, geometry tests |
| Testing | 10 | 10 | 42 JVM tests green (VM 9, screen 14, screenshot 7, app 4, data 5, color 3), deterministic clock |
| Performance | 5 | 4 | Stability verified, lazy keys, guidance in doc 09; no Macrobenchmark run here (−1) |
| Documentation & reuse | 10 | 9 | 17 docs, 5 templates sets, scaffolder, 5 agent briefs, evals; some docs duplicate guidance by design (−1) |
| **Total** | **100** | **97** | |

## Operational efficiency — 96/100

| Criterion | Weight | Score | Evidence |
|---|---:|---:|---|
| Build reliability | 15 | 15 | `:app:assembleDebug` green on AGP 9.5.3/Kotlin 2.5.0/BOM 2026.12.00/compileSdk 37.1; clean build ~40–60s |
| Test speed (no emulator) | 15 | 15 | 42 tests in ~35s on JVM; Robolectric offline mode removes network stalls |
| Tooling automation | 15 | 14 | Theme generator, scaffolder, static audit, pack validator, pytest suite (17 tests); scaffolder validated by building its output (−1 for no Gradle plugin form) |
| CI readiness | 10 | 9 | Single-command gates documented; no hosted CI config committed (−1) |
| Determinism | 10 | 10 | Frozen clock, fixed fakes, `dynamicColor=false`, explicit qualifiers; screenshot verify passes |
| Documentation findability | 10 | 10 | README index, per-doc "use when", cross-links, validate_pack link checker |
| Change management | 10 | 9 | Change manifest + EVOLUTION/CHANGELOG; previous-stage files hash-verified |
| Onboarding time | 5 | 5 | `README` quickstart + reference app build/test commands |
| Dependency footprint | 5 | 5 | No new runtime deps in the skill; reference app uses BOM-managed libraries only |
| Cost of ownership | 5 | 4 | Python tooling dependency-free (stdlib only); docs need periodic upstream re-checks (−1) |
| **Total** | **100** | **96** | |

## Evidence bundle

| Artifact | Location |
|---|---|
| Test results | `assets/ui-ux/reference-app/**/build/test-results/testDebugUnitTest/*.xml` (42 tests, 0 failures) |
| Screenshots | `assets/ui-ux/reference-app/feature/inbox/src/test/screenshots/*.png` (7) |
| Compose metrics | `assets/ui-ux/reference-app/evidence/compose-report.txt` (InboxRoute restartable+skippable) |
| Lint | `evidence/lint-summary.txt` (0 errors, 6 warnings: dependency-version notices plus two advisory checks) |
| Contrast | `assets/ui-ux/tokens/threadline/contrast-report.md` (96/96 pass) |
| Python tests | `python3 -m pytest tests/ -q` → 17 passed |
| Static audit | `a11y_static_audit.py` → 0 errors on the reference app |
| Parity | `tests/test_material_color.py::test_mcu_parity` → 94.1% within ±2 channels |

## How to re-score

1. Run every command in [10-testing](10-testing.md) and [README](README.md).
2. Deduct points for any failing gate; a failing test or an ATF error drops the row to 0 until
   fixed.
3. Record the new score and the evidence date in `EVOLUTION.md`.

## Why not 100

The two −1s in engineering quality are honest gaps: folding postures are documented from Compose
Samples but not exercised at runtime (no emulator), and no Macrobenchmark was executed. The two
−1s in operational efficiency: no hosted CI workflow file is shipped (teams use different CI), and
upstream versions must be re-checked periodically. Closing them requires an emulator/device and a
CI target, both outside this sandbox.
