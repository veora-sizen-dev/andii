# 13 · Repository evidence: how each upstream project was used

All six repositories were cloned on 2026-12-11/12, read at the commit below, and their patterns
were either adopted into the reference app/templates or explicitly rejected. Licenses: Apache-2.0
(Google samples, Material Color Utilities, ATF), MIT (ui-ux-pro-max-skill).

| Repository | Commit | Version markers |
|---|---|---|
| android/nowinandroid | `2982e63cb691ad49cd009aab43dc206fee6699c2` | AGP 9.3.2, Kotlin 2.3.0, Compose BOM 2025.09.01, Hilt 2.59, Roborazzi 1.56 |
| android/compose-samples | `924e1b5587f54f1a8b48c39aee0f30c2f503f97d` | AGP 9.5.3, Kotlin 2.5.0, Compose BOM 2026.12.00, nav3 1.2.2 |
| android/architecture-samples | `ee66e1526b84c026615df032c705842b7d2a521f` | AGP 8.7.3, Kotlin 2.1.10, MVVM branch |
| material-foundation/material-color-utilities | `e7dd2e6b54aa20d9a820aa11598a020e04ff9aa1` | TypeScript 0.4.0, ColorSpec 2021/2025 |
| google/Accessibility-Test-Framework-for-Android | `c65cab02b2a845c29c3da100d6adefd345a144e3` | ATF 2.1, 14 checks, `LATEST` preset |
| nextlevelbuilder/ui-ux-pro-max-skill | `95b29e8302d486bb41278b3e0d3602637d7e059a` | v2.15.0, 194 reasoning rules, 141 UX guidelines |

## Now in Android → architecture, modularization, testing

**What was read:** `build-logic/convention/src/main/kotlin/*` (AndroidLibrary/Feature/Compose
convention plugins, `KotlinAndroid.kt`), `settings.gradle.kts` (module list), `core/designsystem`
(theme + components), `core/ui` (`DevicePreviews`), `core/screenshot-testing/.../ScreenshotHelper.kt`,
`docs/ArchitectureLearningJourney.md`, `docs/ModularizationLearningJourney.md`, `core/navigation`
(Navigation 3 `NavigationState`/`Navigator`), feature module structure (`api`/`impl`).

**Adopted:**
- Module taxonomy (`app`, `core:*`, `feature:*`) and dependency direction → Threadline module
  graph and [11-modular-gradle](11-modular-gradle.md).
- Convention-plugin pattern and `resourcePrefix` → templates in
  `assets/ui-ux/templates/convention-plugins/` and doc 11.
- Device preview specs (`spec:width=…dp,height=…dp,dpi=…`) → `DevicePreviews` in
  `core/designsystem/previews/Previews.kt`.
- Roborazzi + ATF screenshot helper (`checkRoboAccessibility`, `AccessibilityCheckPreset.LATEST`,
  `CheckLevel.Error`, `@GraphicsMode(NATIVE)`, `@LooperMode(PAUSED)`) → `InboxScreenshotTest`.
- Navigation 3 state holder concepts → Threadline `rememberNavBackStack` + entry decorators.
- Test options `targetSdk = 36` for Robolectric → every module.
- UDF/"official architecture is not Clean Architecture" nuance → [01-architecture](01-architecture.md).

**Not adopted:** full Hilt graph (the reference app stays dependency-light), feature `api`/`impl`
split (6 modules do not need it), `core:analytics`/`core:network` (out of scope).

## Compose Samples → adaptive layouts, navigation, theming

**What was read:** `Jetchat/app/src/main/java/com/example/compose/jetchat/JetchatApp.kt` and
`navigation/*.kt`; `Reply` (window size class, `NavigationSuiteType`, folding postures,
`ContrastAwareReplyTheme`); `JetNews` (state/error handling); `Jetsnack` (custom layout/animation);
catalog `gradle/libs.versions.toml`.

**Adopted:**
- `NavDisplay(backStack, onBack, entryDecorators, entryProvider)` + `@Serializable` keys +
  entry-scoped `viewModel { … }` → [12-navigation](12-navigation.md) and ThreadlineApp.
- `rememberSaveableStateHolderNavEntryDecorator` + `rememberViewModelStoreNavEntryDecorator` →
  Threadline app.
- Adaptive navigation container (bottom bar vs rail) and list-detail breakpoints → Threadline
  `ContentType`/`AdaptiveTwoPane`.
- Contrast-aware theming idea → generator's six schemes + `ThreadlineContrast`.
- AGP 9 module syntax (`android { kotlin { compilerOptions … } }`, no kotlin-android plugin) →
  every module in the reference app.

**Not adopted:** Reply's full folding implementation (no emulator), Jetchat's drawer (two
destinations do not need it), sample-specific theming.

## Architecture Samples → MVVM baseline

**What was read:** `app/src/main/java/com/example/android/architecture/blueprints/todoapp/`
(tasks screen, ViewModel, repository, Room + fake remote, flavors, Hilt), test sources.

**Adopted:**
- ViewModel + repository + observable reads, `Result`-style error handling → `InboxViewModel`.
- Fake data source for tests → `FakeMessageRepository`.
- Shared test utilities / `MainDispatcherRule` idea → feature test template.

**Not adopted:** XML/View system, flavors (not needed for a Compose reference), `LiveData`.

## Material Color Utilities → the color engine

**What was read:** TypeScript `dynamiccolor`, `hct`, `palettes`, `scheme`, `blend`, `contrast`,
`MaterialDynamicColors`, the Kotlin port, and the 0.4.0 release. Bundled with esbuild
(`/home/ubuntu/work/mcu-ref/mcu.cjs`) to generate reference matrices.

**Adopted:**
- HCT/CAM16 math and tone-based palette construction → `scripts/ui_ux/material_color.py`.
- 37-role scheme + contrast levels (-1…1) → `m3-color-spec-2021.json` and `generate_theme.py`.
- Official outputs as the parity oracle: 4,440 role colors compared, 94.1% within ±2 channels
  (see [04-design-tokens](04-design-tokens.md)).

**Not adopted:** the TS runtime as a build dependency (Python keeps the skill dependency-free),
ColorSpec 2025's extended roles (documented limitation).

## Accessibility Test Framework → the runtime accessibility gate

**What was read:** `checks/*` (14 checks), `AccessibilityCheckPreset`, localized check messages
(`resources-ar`, `resources-b+es+419`, …), Espresso integration, protos.

**Adopted:**
- Check taxonomy → [06-accessibility](06-accessibility.md) table.
- `LATEST` preset at Error level in Roborazzi captures (via `roborazzi-accessibility-check`) →
  `InboxScreenshotTest`, run on 7 screenshots.
- The idea that findings must fail CI → static audit + ATF gate.

**Not adopted:** Espresso instrumentation (no emulator here), custom check subclasses.

## ui-ux-pro-max-skill → UX heuristics and specialist workflows

**What was read:** `data/ux-guidelines.csv` (141 guidelines), `data/ui-reasoning.csv` (194 rules),
`scripts/design_system.py`, `scripts/search.py`, `templates/`, RTL language handling
(`_RTL_LANGUAGES`), accessibility refresh notes in `docs/journals/`.

**Adopted:**
- UX heuristic structure (hierarchy, feedback, error prevention, empty states) → checklists in
  docs 02/03/06 and the specialist briefs.
- RTL language list and text-expansion checks → [07-localization-rtl](07-localization-rtl.md).
- Design-system generation mindset (tokens before screens) → the generator + token docs.

**Not adopted:** the web/HTML-oriented stack catalog, Python search runtime (we keep static docs).

## Cross-repo patterns that became reusable assets

| Pattern | Source repos | Artifact in this skill |
|---|---|---|
| Module taxonomy + convention plugins | NIA, Compose Samples | `templates/convention-plugins/`, doc 11 |
| NavDisplay + entry decorators | Compose Samples, NIA | Threadline app, doc 12 |
| Adaptive list-detail + nav container | Compose Samples (Reply), NIA | `core/ui/AdaptiveTwoPane.kt`, doc 05 |
| Device preview matrix | NIA | `previews/Previews.kt` |
| Roborazzi + ATF | NIA | `InboxScreenshotTest`, doc 10 |
| HCT palette generation | MCU | `material_color.py`, doc 04 |
| Accessibility checks | ATF | doc 06, audit rules |
| UX heuristics/RTL | ui-ux-pro-max | docs 02/06/07, agent briefs |
| MVI ViewModel + fakes | Architecture Samples, NIA | `InboxViewModel`, scaffold templates |

## Reproducing the evidence

```bash
# clones (commits above)
git clone https://github.com/android/nowinandroid.git
git clone https://github.com/android/compose-samples.git
git clone https://github.com/android/architecture-samples.git
git clone https://github.com/material-foundation/material-color-utilities.git
git clone https://github.com/google/Accessibility-Test-Framework-for-Android.git
git clone https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git

# reference app
cd assets/ui-ux/reference-app
gradle :app:assembleDebug testDebugUnitTest verifyRoborazziDebug -Probolectric.dependency.dir=<jars>

# tooling
python3 -m pytest tests/ -q
python3 scripts/ui_ux/a11y_static_audit.py --root assets/ui-ux/reference-app --fail-on error
```
