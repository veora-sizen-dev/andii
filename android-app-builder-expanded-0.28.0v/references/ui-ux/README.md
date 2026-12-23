# UI/UX domain pack — native Android, Jetpack Compose, Material 3

This pack is the Frontend & UI/UX half of the `android-app-builder` skill. It is written for
native Android (Kotlin + Compose), not WebView wrappers, and it is backed by six upstream
repositories that were cloned, read and executed against a real reference app. Every claim that
matters has a file path, a command or a test result behind it.

Start here, then jump to the topic you need:

| # | Document | Use it when |
|---|---|---|
| 01 | [Architecture](01-architecture.md) | Designing a feature: UDF/MVVM/MVI, module boundaries, DI, error modelling |
| 02 | [Screen generation](02-screen-generation.md) | Adding a screen end-to-end, from contract to tests |
| 03 | [Components](03-components.md) | Choosing or building a Compose component (rows, tags, states, scaffolds) |
| 04 | [Design tokens](04-design-tokens.md) | Colors, typography, spacing, shapes, dynamic color, contrast levels |
| 05 | [Adaptive layouts](05-adaptive-layouts.md) | Phones → tablets → foldables → desktop, list-detail, navigation containers |
| 06 | [Accessibility](06-accessibility.md) | Semantics, touch targets, TalkBack, ATF checks, the a11y gate |
| 07 | [Localization & RTL](07-localization-rtl.md) | Strings, plurals, bidi, Arabic/Hebrew layouts, pseudo-locales |
| 08 | [Motion](08-motion.md) | Motion tokens, reduced motion, transitions, predictive back |
| 09 | [Performance](09-performance.md) | Compose stability, compiler metrics, lazy layouts, baseline profiles |
| 10 | [Testing](10-testing.md) | ViewModel, Compose, screenshot, accessibility and lint tests without an emulator |
| 11 | [Modular Gradle](11-modular-gradle.md) | Convention plugins, version catalogs, module types, build speed |
| 12 | [Navigation](12-navigation.md) | Navigation 3 keys, back stacks, entry-scoped ViewModels, deep links |
| 13 | [Repository evidence](13-repository-evidence.md) | Which upstream file informed which part of this pack |
| 14 | [Specialist workflows](14-specialist-workflows.md) | How to brief and sequence UI/UX specialist agents |
| 15 | [Quality scorecard](15-quality-scorecard.md) | The ≥95/100 rubric and its evidence |
| 16 | [Limitations](16-limitations.md) | What this pack does not cover, and why |

## Executable parts

Everything below is runnable; the reference app is the proof.

| Path | What it is |
|---|---|
| `scripts/ui_ux/generate_theme.py` | Material 3 color/token generator (HCT/CAM16, 6 schemes, WCAG report, Compose output) |
| `scripts/ui_ux/material_color.py` | Dependency-free HCT/CAM16 color engine used by the generator and tests |
| `scripts/ui_ux/a11y_static_audit.py` | Fast source-level accessibility/RTL/localization gate |
| `scripts/ui_ux/scaffold_screen.py` | Generates a compiling MVI feature module from templates |
| `scripts/ui_ux/validate_pack.py` | Checks links, scripts, JSON, manifest and required files before shipping |
| `assets/ui-ux/templates/feature-module/` | The templates the scaffolder renders (contract, ViewModel, screen, route, tests, strings) |
| `assets/ui-ux/templates/convention-plugins/` | Now-in-Android-style build-logic convention plugins for larger module graphs |
| `assets/ui-ux/reference-app/` | **Threadline**: a 6-module app that builds, tests and screenshots green |
| `assets/ui-ux/tokens/` | Derived M3 color spec + generated Threadline tokens and contrast report |
| `assets/ui-ux/agents/` | Specialist agent briefs (architect, design system, a11y, adaptive, test) |
| `evals/ui-ux/` | Evaluation cases for screen-generation and audit tasks |
| `tests/` | Python tests for the color engine and tooling (pytest) |

## The reference app in one paragraph

**Threadline** is a small inbox app built to exercise every rule in this pack: five Gradle
modules plus the app (`core:model`, `core:data`, `core:ui`, `core:designsystem`,
`feature:inbox`), an MVI ViewModel with `SavedStateHandle`, Navigation 3 with entry-scoped
ViewModels, a generated Material 3 palette with six schemes (light/dark × standard/medium/high
contrast) and dynamic color, an adaptive list-detail layout at the 600dp/840dp breakpoints,
bottom bar vs navigation rail, full Arabic strings with all six plural forms, RTL-mirrored
layout, bidi-safe content text, and 42 JVM tests (ViewModel, Compose semantics, screenshot and
ATF accessibility) that run without an emulator.

```bash
cd assets/ui-ux/reference-app
export ANDROID_HOME=/path/to/sdk JAVA_HOME=/path/to/jdk21
gradle :app:assembleDebug
gradle testDebugUnitTest verifyRoborazziDebug -Probolectric.dependency.dir=/path/to/robolectric-jars
```

## How to use this pack with the rest of the skill

1. Read [02-screen-generation](02-screen-generation.md) before writing a new screen.
2. Use `scaffold_screen.py` to create the module, then replace the placeholder state with the
   real domain model.
3. Generate or refresh the palette with `generate_theme.py` instead of hand-picking colors.
4. Run `a11y_static_audit.py` on every change, and the Robolectric/ATF suite before merging.
5. Brief the relevant specialist from `assets/ui-ux/agents/` for larger efforts
   ([14-specialist-workflows](14-specialist-workflows.md)).

Upstream sources, versions and licenses are listed in
[13-repository-evidence](13-repository-evidence.md).

## Verification status

| Gate | Result | Where |
|---|---|---|
| Build | `:app:assembleDebug` SUCCESS | `assets/ui-ux/reference-app/evidence/` |
| Tests | 42 JVM tests, 0 failures | `evidence/test-summary.txt` |
| Screenshots + ATF | 7 states verified, ATF Error level clean | `feature/inbox/src/test/screenshots/` |
| Lint | 0 errors, 6 advisory warnings | `evidence/lint-summary.txt` |
| Contrast | 96/96 text pairs pass | `assets/ui-ux/tokens/threadline/contrast-report.md` |
| Scorecard | engineering 97/100, operational 96/100 | [15-quality-scorecard](15-quality-scorecard.md) |

History and integrity: `VALIDATION-REPORT.md` (all gates), `EVOLUTION.md` (cycles), `CHANGELOG.md` (release notes),
`change-manifest.json` (per-file changes and preserved SHA-256 hashes).
