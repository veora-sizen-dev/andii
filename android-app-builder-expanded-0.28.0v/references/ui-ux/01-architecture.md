# 01 · UI architecture: UDF, MVVM/MVI and module boundaries

## What good looks like

A screen is a pure function of an immutable state; every intent is an action; side effects are
one-shot events. Data flows down, events flow up. This is the same model Now in Android describes
as unidirectional data flow (UDF) and the same one Compose Samples' Jetchat/Reply implement per
feature — with one important nuance from the Now in Android docs: *official architecture is not
"Clean Architecture"*. Do not add layers that only forward calls.

```
UI (Compose) ──actions──▶ ViewModel ──calls──▶ Repository ──▶ data sources
     ▲                        │
     └──── StateFlow ◀────────┘        one-shot effects (Channel → Flow)
```

## The three layers this pack uses

| Layer | Module | Rules |
|---|---|---|
| UI | `feature:<name>` | Stateless `Screen` + stateful `Route`. No data access, no `Context` beyond resources. |
| Presentation logic | `feature:<name>` | `ViewModel` exposes `StateFlow<UiState>`, accepts `Action`, emits `Effect`. Survives config change; selection goes to `SavedStateHandle`. |
| Data | `core:data` (+ `core:model`) | Interfaces returning `Flow` for reads and `suspend fun …: Result<T>` for writes. Fakes for tests. |

The reference implementation is `feature/inbox/src/main/kotlin/com/threadline/feature/inbox/`:
`InboxContract.kt` (State/Action/Effect), `InboxViewModel.kt`, `InboxScreen.kt` (stateless),
`InboxRoute.kt` (wiring). Read those four files before writing a new feature.

## State modelling rules

1. **One state class per screen**, `@Immutable`, with derived properties instead of duplicated
   flags:

   ```kotlin
   @Immutable
   data class InboxUiState(
       val isLoading: Boolean = true,
       val isRefreshing: Boolean = false,
       val messages: List<Message> = emptyList(),
       val selectedId: String? = null,
       @param:StringRes val errorRes: Int? = null,
   ) {
       val isEmpty: Boolean get() = !isLoading && errorRes == null && messages.isEmpty()
       val hasContent: Boolean get() = !isLoading && errorRes == null && messages.isNotEmpty()
       val selectedMessage: Message? get() = messages.firstOrNull { it.id == selectedId }
   }
   ```

2. **Model every terminal state**: loading, empty, error, content — plus refreshing and
   selection. A screen that only models "content" will show a blank page on first run.
3. **No Android types in the model layer.** Strings are `@StringRes Int` until the composable
   resolves them; `Context.getString` in a ViewModel is a lint error waiting to happen.
4. **Selection and filters belong in `SavedStateHandle`** (and in the navigation key when they
   define a destination). The inbox restores `selectedId` after process death and drops a
   selection that no longer exists in the current filter.
5. **Actions are sealed and exhaustive**; `when (action)` without `else` makes new actions a
   compile error rather than a silent no-op.

## Effects: exactly once

Use a `Channel(Channel.BUFFERED)` exposed as `Flow` for snackbars/navigation events. A
`SharedFlow(replay = 0)` also works; a `StateFlow` does not — it replays on rotation. Collect in
the route with `LaunchedEffect(viewModel)` and resolve strings with `LocalResources.current`
(configuration-aware, see [06-accessibility](06-accessibility.md) for the lint rule).

```kotlin
private val _effects = Channel<InboxEffect>(Channel.BUFFERED)
val effects: Flow<InboxEffect> = _effects.receiveAsFlow()
```

## Concurrency rules

- `viewModelScope` for all work; never `GlobalScope`.
- Coalesce duplicate user actions with a `Mutex.tryLock()` (the refresh button) instead of
  launching N parallel refreshes.
- Keep repository reads cold/observable (`Flow`), so the ViewModel can `combine` them with local
  UI state later without rewriting.
- Errors are values (`Result<T>`), not exceptions thrown across layers; the ViewModel maps them
  to a state flag plus a snackbar effect.

## Dependency injection

The reference app passes the repository into `InboxRoute` explicitly — the smallest thing that
works, and the reason the screen is testable without a DI graph. For production, prefer Hilt as
in Now in Android (`@HiltViewModel`, constructor injection, `hiltViewModel()` in the route) or
Koin if the project already uses it. Rules that survive either choice:

- ViewModels never construct repositories; they receive interfaces.
- Fakes implement the same interface and live in `core:data` (or a `data-test` module).
- Entry-scoped ViewModels (Navigation 3) are created through a factory that can read the entry's
  `SavedStateHandle` — see [12-navigation](12-navigation.md).

## Error and offline behaviour

| Situation | UI |
|---|---|
| First load fails, no cached data | Full-screen error state with Retry |
| Refresh fails with data on screen | Keep content, show snackbar, keep a retry affordance |
| Empty result | Empty state explaining what will appear, with an action when meaningful |
| Long load | Loading state with a live-region announcement |

## What we deliberately did not copy

- **Multi-layer "domain" modules that only pass through** (repository → use case → ViewModel)
  when there is no business rule. Now in Android's own docs warn against this.
- **Event buses** for UI events; they hide ownership and replay badly.
- **`LiveData`** in new code; `StateFlow` + `collectAsStateWithLifecycle()` is the current
  default in all three Google samples.

## Checklist

- [ ] Contract file exists with `@Immutable` state, sealed actions, sealed effects.
- [ ] ViewModel has no Android framework imports except `SavedStateHandle`/`@StringRes`.
- [ ] Screen takes `state` + `onAction`, no ViewModel parameter.
- [ ] Route is the only place that knows about the ViewModel and the repository.
- [ ] Every terminal state has a preview and a test.
- [ ] `./gradlew :feature:<name>:testDebugUnitTest` is green.

Next: [02-screen-generation](02-screen-generation.md).
