# 10 · Testing native UI without an emulator

Threadline runs 42 JVM tests in ~35s with no device: ViewModel logic, Compose semantics,
screenshots and the Accessibility Test Framework. This document is the recipe.

## Test pyramid used here

| Layer | Count (Threadline) | Tool | Runtime |
|---|---|---|---|
| Pure logic | 8 (color contrast 3 + repository 5) | JUnit4, Truth | ms |
| ViewModel / state machine | 9 | coroutines-test, Turbine, `MainDispatcherRule` | ms |
| Compose semantics | 14 | Robolectric + `createComposeRule()` | seconds |
| Screenshot + ATF | 7 | Roborazzi + `roborazzi-accessibility-check` | seconds |
| App navigation | 4 | Robolectric + real NavDisplay | seconds |

Instrumented tests (Espresso/`createAndroidComposeRule`) remain necessary for camera, biometrics,
permissions and real rendering — but they are not the first line of defence.

## Setup that makes it work

`gradle/libs.versions.toml`:

```toml
robolectric = "4.18.1"
roborazzi = "1.81.0"
accessibilityTestFramework = "2.1"
```

Module:

```kotlin
android {
    testOptions { unitTests { isIncludeAndroidResources = true } }
    defaultConfig { testOptions.targetSdk = 36 }   // Robolectric's newest android-all jar
}
dependencies {
    testImplementation(libs.robolectric)
    testImplementation(libs.androidx.compose.ui.test.junit4)
    testImplementation(libs.roborazzi)
    testImplementation(libs.roborazzi.compose)
    testImplementation(libs.roborazzi.accessibility.check)
    testImplementation(libs.truth)
    testImplementation(libs.turbine)
    testImplementation(libs.kotlinx.coroutines.test)
}
```

`src/test/resources/robolectric.properties`: `sdk=36`.

### Offline Robolectric

Robolectric downloads its ~200MB `android-all` jar on first use. In air-gapped CI, pre-populate a
directory and pass it:

```bash
gradle testDebugUnitTest -Probolectric.dependency.dir=/opt/robolectric-deps
```

The root build script converts the property into
`-Drobolectric.offline=true -Drobolectric.dependency.dir=…` for every `Test` task. Without the
property, the normal download path is used. (In this sandbox the default download fails its
checksum check; offline mode is the supported path.)

## ViewModel tests

```kotlin
@get:Rule val mainDispatcherRule = MainDispatcherRule()   // UnconfinedTestDispatcher

@Test fun `selecting a message persists the id and marks it read`() = runTest {
    val savedState = SavedStateHandle()
    val vm = InboxViewModel(FakeMessageRepository(now = { FIXED }, latencyMillis = 0), savedState, InboxFilter.All)

    vm.onAction(InboxAction.Select("1"))

    assertThat(vm.uiState.value.selectedMessage?.unread).isFalse()
    assertThat(savedState.get<String>("selectedId")).isEqualTo("1")
}
```

Turbine for flows:

```kotlin
vm.effects.test { assertThat(awaitItem()).isEqualTo(InboxEffect.ShowSnackbar(R.string.inbox_action_failed)) }
```

Test the seams: filter switching, selection dropped after unstar, failure with and without
content, retry recovery, `SavedStateHandle` restoration.

## Compose semantics tests

```kotlin
@RunWith(AndroidJUnit4::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class InboxScreenTest {
    @get:Rule val composeRule = createComposeRule()

    @Test fun `unread rows expose a state description`() {
        composeRule.setContent { ThreadlineTheme(dynamicColor = false) { InboxScreen(previewState(), …) } }
        composeRule.onNodeWithText("Maya Chen")
            .assert(SemanticsMatcher.expectValue(SemanticsProperties.StateDescription, "Unread"))
    }
}
```

Patterns that pay off:

- Assert semantics (`Heading`, `StateDescription`, contentDescription), not pixels.
- Ambiguous text: use `onAllNodesWithText(...).assertCountEquals(n)` or unique strings.
- Duplicate subject in top bar + body → assert on the body or use `onAllNodes…[0]`.
- Geometry assertions for RTL mirroring (star centre left vs right).
- Touch targets via `touchBoundsInRoot`, not `size` (Material expands touch targets).
- Device overrides: `DeviceConfigurationOverride.Companion.FontScale(2f)` and
  `…LayoutDirection(LayoutDirection.Rtl)` (import alias needed).

## Screenshot + ATF tests

```kotlin
@RunWith(AndroidJUnit4::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@LooperMode(LooperMode.Mode.PAUSED)
class InboxScreenshotTest {
    @get:Rule val composeRule = createComposeRule()

    @Test @Config(qualifiers = "w411dp-h891dp-xxhdpi")
    fun phoneLight() {
        composeRule.setContent { ThreadlineTheme(dynamicColor = false) { InboxScreen(previewState(), …) } }
        composeRule.onRoot().checkRoboAccessibility(
            RoborazziATFAccessibilityCheckOptions(
                failureLevel = CheckLevel.Error,
                checker = RoborazziATFAccessibilityChecker(preset = AccessibilityCheckPreset.LATEST),
            ),
        )
        composeRule.onRoot().captureRoboImage("src/test/screenshots/inbox_phone_light.png")
    }
}
```

Commands:

```bash
gradle recordRoborazziDebug -Probolectric.dependency.dir=/opt/robolectric-deps   # write baselines
gradle verifyRoborazziDebug -Probolectric.dependency.dir=/opt/robolectric-deps   # CI compare
```

Commit the PNGs under `src/test/screenshots/` (7 files, ~650KB in Threadline). Review them in the
PR diff — a screenshot change is a design change.

Determinism rules: freeze `nowMillis`, use fixed fake data, `dynamicColor = false`, explicit
`darkTheme`, fixed qualifiers, no animations, no network. A flaky screenshot usually means a
clock, a locale or an animation leaked into the composition.

## Qualifiers cheat sheet

| Scenario | `@Config(qualifiers = …)` |
|---|---|
| Phone portrait | `w411dp-h891dp-xxhdpi` |
| Tablet | `w1280dp-h800dp-mdpi` |
| Arabic RTL | `ar-rSA-ldrtl-w411dp-h891dp-xxhdpi` |
| Dark theme | `night-w411dp-h891dp-xxhdpi` (or `ThreadlineTheme(darkTheme = true)`) |

## Lint

```bash
gradle lintDebug
```

Fix errors, review warnings. Compose lint rules catch real bugs (`LocalContextGetResourceValueCall`,
`ModifierParameter`, `RememberReturnType`, `UnrememberedMutableState`). In this cycle lint found a
`context.getString` inside a `LaunchedEffect`; the fix was `LocalResources.current`.

## CI pipeline

```yaml
- run: python3 scripts/ui_ux/a11y_static_audit.py --root . --fail-on error
- run: gradle :app:assembleDebug :app:lintDebug
- run: gradle testDebugUnitTest verifyRoborazziDebug -Probolectric.dependency.dir=$RUNNER_TOOL_CACHE/robolectric
- uses: actions/upload-artifact@v4
  with: { name: screenshots, path: "**/src/test/screenshots/*.png" }
```

Nightly: full device matrix (phone/foldable/tablet), Macrobenchmark, and a TalkBack smoke test on
a real device.

## Checklist

- [ ] Every ViewModel branch has a test.
- [ ] Every terminal state has a semantics test and a screenshot.
- [ ] ATF Error level is clean on phone, tablet, dark, RTL.
- [ ] Baselines are committed and reviewed.
- [ ] Tests run offline (no network, frozen clock).
