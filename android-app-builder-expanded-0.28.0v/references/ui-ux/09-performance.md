# 09 · Performance

## The three numbers that matter

1. **Recomposition count** per interaction (Compose compiler metrics + Layout Inspector).
2. **Frame time** (Macrobenchmark/JankStats): no frame > 16.6ms at 60Hz, > 8.3ms at 120Hz.
3. **Startup time** (cold/warm, `StartupTimingMetric` in Macrobenchmark).

## Stability first

Compose skips a composable only when all parameters are stable. Rules:

- Annotate state/model classes `@Immutable` when they truly are (all `val`, immutable contents).
  Threadline: `Message` and `InboxUiState` are `@Immutable`; `List<T>` parameters are not stable
  by default, so annotate the *holder* and never mutate it.
- Prefer `ImmutableList`/`kotlinx.collections.immutable` for collections in state if you see
  unstable warnings you cannot fix with annotations.
- Lambdas are stable in Compose 1.5+ (strong skipping), but avoid capturing changing values in
  hot lambdas.

## Compose compiler reports

```kotlin
composeCompiler {
    reportsDestination.set(layout.buildDirectory.dir("compose_reports"))
    metricsDestination.set(layout.buildDirectory.dir("compose_metrics"))
}
```

`build/compose_reports/<module>-composables.txt` lists every composable with `restartable`,
`skippable` and parameter stability. Threadline's report after the fix pass: **all composables
restartable + skippable, all parameters stable** (7 composables in `feature:inbox`). Treat a new
`unstable` parameter as a review blocker.

## Lazy layouts

- Stable `key` on every item (`key = { it.id }`); never index.
- Provide `contentType` when rows have different layouts, so reuse pools stay effective.
- Hoist item state out of the item lambda; do not create `remember` inside `items {}` for state
  that must survive scroll (it is disposed).
- Avoid nested scrollables in the same direction; use a single `LazyColumn` with sections.
- `contentPadding` instead of spacer items at the edges.

## State reads

- Read state as deep as possible: pass `String`/`Int` to leaf composables instead of the whole
  state object, so only the leaf recomposes.
- `derivedStateOf` for values computed from frequently changing state (scroll position → show FAB).
- Avoid writing state during composition; use `SideEffect`/`LaunchedEffect`.
- Use `snapshotFlow` to convert state changes into flows for analytics/debouncing.

## Images

- Coil 3 (`AsyncImage`) with explicit `size` and `contentScale`; decode at the display size.
- Placeholder + crossfade ≤ 200ms; no full-screen shimmer that never ends.
- Prefetch the next page in lists; cancel on dispose (Coil does this per request).

## Baseline profiles and startup

- Add `androidx.baselineprofile` + a `:baselineprofile` module with Macrobenchmark
  (`StartupTimingMetric`, `FrameTimingMetric`), generate on a physical device/emulator in CI.
- Keep the `Application.onCreate` empty of heavy work; initialize SDKs lazily or with
  `androidx.startup` and `Initializer` ordering.
- Compose: enable R8 full mode in release; keep rules for reflection-based libs only.

## Jank and tracing

- `JankStats` per window in debug builds; report frames > 16ms with the screen name.
- `androidx.tracing` (`trace("Inbox: bind rows") { … }`) around expensive mapping, visible in
  Perfetto/system trace.
- `Composition Tracing` in Android Studio for recomposition hotspots.

## Build performance (developer loop)

- Version catalog + convention plugins (see [11-modular-gradle](11-modular-gradle.md)).
- Configuration cache on (`org.gradle.configuration-cache=true`), build cache on.
- `android.enableJetifier=false`, non-transitive R classes (`android.nonTransitiveRClass=true`).
- Screenshot tests are the slowest JVM tests: keep them per-feature, run ATF on 2–3 device
  qualifiers, not the full matrix, on every PR; full matrix nightly.
- In this sandbox, a clean `:app:assembleDebug` takes ~40–60s and the full 42-test suite ~35s with
  warm Gradle caches; Robolectric offline avoids network stalls.

## Anti-patterns

- `collectAsState()` in a screen that also passes the state down → whole tree recomposes.
- `remember { mutableStateOf(...) }` for state that belongs to the ViewModel.
- Formatting dates/numbers inside `items {}` on every recomposition — precompute in the mapper.
- Animating layout in list items.
- `Modifier.background(Color.White)` — breaks dark theme and forces a layer.

## Checklist

- [ ] Compiler report: no unstable parameters in new composables.
- [ ] Lazy lists have keys and contentType.
- [ ] No state writes during composition.
- [ ] Baseline profile generated and shipped for release.
- [ ] Macrobenchmark startup + scroll budgets defined and tracked.
