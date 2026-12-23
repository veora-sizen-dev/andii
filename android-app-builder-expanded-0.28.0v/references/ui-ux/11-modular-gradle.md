# 11 · Modular Gradle, convention plugins and version catalogs

## Module graph

```
:app
 ├── :feature:inbox        (api :core:ui, impl :core:designsystem, :core:model, :core:data)
 ├── :core:ui              (api :core:designsystem)
 ├── :core:designsystem
 ├── :core:data            (api :core:model)
 └── :core:model
```

Rules:

- Features depend on `core:*`, never on each other. Cross-feature navigation goes through the
  app's `NavDisplay` and serializable keys, not through direct calls.
- `core:ui` exposes shared UI infrastructure (window size class, adaptive containers, semantics
  helpers, time formatting) and re-exports the design system with `api`.
- `core:model` stays framework-free except the `@Immutable` annotation.
- Tests live in the module they test; fakes live next to the interface (`FakeMessageRepository` in
  `core:data`) or in a dedicated `data-test` module when several features need them.

## Version catalog

All versions in `gradle/libs.versions.toml`; modules reference `libs.*` and `projects.core.model`
(type-safe accessors, `enableFeaturePreview("TYPESAFE_PROJECT_ACCESSORS")`). No version strings in
module build files. One BOM for Compose:

```toml
[versions]
agp = "9.5.3"
kotlin = "2.5.0"
composeBom = "2026.12.00"
compileSdk = "37"
compileSdkMinor = "1"
minSdk = "24"
targetSdk = "37"

[libraries]
androidx-compose-bom = { module = "androidx.compose:compose-bom", version.ref = "composeBom" }
```

## AGP 9 specifics (what the samples do now)

AGP 9 ships built-in Kotlin support: modules apply `com.android.application`/`com.android.library`
plus `org.jetbrains.kotlin.plugin.compose`, and configure the compiler through

```kotlin
android {
    kotlin { compilerOptions { jvmTarget.set(JvmTarget.JVM_17) } }
}
```

Do **not** add `org.jetbrains.kotlin.android` — it conflicts with the built-in Kotlin plugin. This
is exactly how Compose Samples (AGP 9.5.3/Kotlin 2.5.0) and Now in Android (AGP 9.3.2) are built
in the versions inspected for this pack.

## Convention plugins (Now in Android pattern)

For multi-module apps, extract module configuration into `build-logic/convention`:

```
build-logic/
 ├── convention/build.gradle.kts
 └── convention/src/main/kotlin/
     ├── AndroidLibraryConventionPlugin.kt
     ├── AndroidFeatureConventionPlugin.kt
     ├── AndroidComposeConventionPlugin.kt
     └── KotlinAndroid.kt
```

Each plugin applies the base plugins and sets compileSdk/minSdk/Java version/test options in one
place. A feature module's build file becomes:

```kotlin
plugins {
    id("nowinandroid.android.feature")
    id("nowinandroid.android.library.compose")
}
android { namespace = "com.example.feature.inbox" }
dependencies { implementation(projects.core.data) }
```

Benefits measured upstream: consistent compiler flags, one place to bump compileSdk, less
copy-paste. Cost: a build-logic module and plugin ids to maintain. Use convention plugins when
there are ≥4 library modules; the reference app (6 modules) keeps explicit files for readability
and shows the convention-plugin templates separately in `assets/ui-ux/templates/convention-plugins/`.

## Resource prefixes

Multi-module apps collide on resource names (`R.string.title` in three modules). Set a prefix per
module:

```kotlin
android {
    resourcePrefix = "inbox_"
}
```

Now in Android derives it from the module path in its convention plugin. Threadline uses the
`inbox_` prefix manually and keeps feature strings in the feature module.

## Build speed settings

```properties
org.gradle.parallel=true
org.gradle.caching=true
org.gradle.configuration-cache=true
android.nonTransitiveRClass=true
android.useAndroidX=true
kotlin.code.style=official
```

- Configuration cache: incompatible plugins must be updated; measure before enabling in a legacy
  project.
- `nonTransitiveRClass` reduces R class size and build time.
- Keep `minSdk` as high as the product allows; desugaring only where needed.
- Use `--no-daemon` in CI containers with limited memory; `-Xmx3g` is enough for this app.

## Dependency hygiene

- No `implementation` of a library that leaks through a public API — use `api` deliberately.
- Prefer BOMs (Compose, Firebase) over per-artifact versions.
- Run `gradle :app:dependencies --configuration debugRuntimeClasspath` before adding a library;
  check for duplicate coroutines/okio versions.
- Keep the dependency graph acyclic; Gradle fails on cycles but only at configuration time.

## Compatibility notes from this cycle

| Tool | Version used | Note |
|---|---|---|
| Gradle | 9.6.0 | AGP 9.5.3 requires Gradle 9.x |
| AGP | 9.5.3 | built-in Kotlin; `testOptions.targetSdk` only on libraries |
| Kotlin | 2.5.0 | Compose compiler plugin must match |
| Compose BOM | 2026.12.00 | needs compileSdk 37 (+minor 1) |
| Robolectric | 4.18.1 | API 36 android-all jar |
| Roborazzi | 1.81.0 | plugin id `io.github.takahirom.roborazzi` |

## Checklist

- [ ] Every version in the catalog; no literals in module files.
- [ ] No feature→feature dependencies.
- [ ] Resource prefixes set on library modules.
- [ ] Convention plugins (or documented equivalent) for ≥4 modules.
- [ ] Configuration cache + build cache enabled and measured.
