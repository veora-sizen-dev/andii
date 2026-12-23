# 1. Android Axis — 0.27.0v

Verified stack (2026-12-23, see SOURCES.md): Kotlin 2.5.0 stable (2 Dec 2026), Jetpack Compose 1.13.1 stable (16 Dec 2026), AGP 9.0.1 stable with built-in Kotlin (9.6 series still alpha — not pinned), Gradle 9.x, Firebase Android BoM 35.3.0. Package floor: API 24; compile/target Android 16/17 generation (API 36+).

Skills on this axis: B-04 android-feature-module-scaffolder, C-01 gradle-build-runner, D-01 android-test-runner, X-01 android-hilt-di-wiring, X-02 android-data-layer-designer (Room/DataStore/WorkManager), X-03 android-release-performance (R8, Baseline Profiles, AAB budgets), X-04 android-version-compat-matrix.

Rules: constructor injection via Hilt (no service locators in feature code); Room is the single source of truth for offline data; DataStore for preferences/proto (never SharedPreferences for new code); WorkManager for deferrable work with explicit constraints; R8 enabled in release with reviewed keep rules; Baseline Profiles generated per release for startup-critical paths.
