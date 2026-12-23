# Convention plugins (build-logic) template

A `build-logic` included build that centralises Android/Kotlin/Compose configuration, so feature
and core modules declare only what makes them different. Extracted from Now in Android's
`build-logic/convention` (AGP 9 + built-in Kotlin era) and trimmed for the Threadline versions
(AGP 9.5.3, Kotlin 2.5.0, compileSdk 37.1, minSdk 24).

## When to use

- More than ~8 modules, or more than one app module (app + benchmark/test).
- New modules should not copy 40 lines of `android { … }` each time.
- Below that threshold, the plain module files in `assets/ui-ux/reference-app` are simpler.

## Install

```text
project/
├── settings.gradle.kts          # pluginManagement { includeBuild("build-logic") }
├── build-logic/
│   ├── settings.gradle.kts
│   ├── gradle/libs.versions.toml   # or version catalog from the root via import
│   └── convention/
│       ├── build.gradle.kts
│       └── src/main/kotlin/
│           ├── __PACKAGE__/KotlinAndroid.kt
│           ├── __PACKAGE__/AndroidLibraryConventionPlugin.kt
│           ├── __PACKAGE__/AndroidComposeLibraryConventionPlugin.kt
│           └── __PACKAGE__/AndroidFeatureConventionPlugin.kt
```

1. Replace `__PACKAGE__` with your package (e.g. `com.example.buildlogic`).
2. Register the plugins in `build-logic/convention/build.gradle.kts` (file in this folder).
3. Add to root `settings.gradle.kts`:

```kotlin
pluginManagement {
    includeBuild("build-logic")
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
```

4. In a module:

```kotlin
plugins {
    alias(libs.plugins.example.android.library)        // id: "example.android.library"
    alias(libs.plugins.example.android.library.compose)
    alias(libs.plugins.example.android.feature)        // optional: feature deps
}
```

## Rules

- Convention plugins never add product dependencies silently; they add *test* infrastructure and
  configuration only. Feature dependencies live in the feature plugin (compose, lifecycle,
  navigation, designsystem) and are `api`/`implementation` by deliberate choice.
- Keep `compileSdk`/`minSdk`/JVM target in exactly one place (`KotlinAndroid.kt`).
- `testOptions.targetSdk = 36` stays in the library plugin while Robolectric 4.18 is the test
  runtime (API 36); remove when the jar catches up.
- `resourcePrefix` derived from the module path prevents resource merging collisions.
- Warnings-as-errors is opt-in via a Gradle property so local spikes do not block.
