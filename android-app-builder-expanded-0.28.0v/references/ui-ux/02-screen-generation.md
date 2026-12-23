# 02 · Screen generation: from request to tested screen

This is the recipe an agent (or a person) follows for every new screen. It takes 30–90 minutes
for a simple list/detail screen and produces a module that compiles, renders every state,
survives rotation, mirrors in RTL and passes accessibility checks.

## Step 0 — Classify the screen

| Shape | Examples | Layout strategy |
|---|---|---|
| List | Inbox, search results, settings index | `LazyColumn` + empty/loading/error states |
| List-detail | Mail, notes, contacts | Adaptive two-pane at 600/840dp; compact pushes detail |
| Detail | Article, profile | Scrollable column, top bar with back, share/star actions |
| Form | Login, checkout | Field validation in state, error text tied to fields, IME actions |
| Dashboard | Analytics | Grid of cards, stable keys, skeleton loading |

Write the classification down; it determines which template sections you keep.

## Step 1 — Scaffold the module

```bash
python3 scripts/ui_ux/scaffold_screen.py \
    --name profile --package com.example.feature.profile \
    --project /path/to/project
```

The scaffolder renders `assets/ui-ux/templates/feature-module/` into `feature/profile/`:
`ProfileContract.kt`, `ProfileViewModel.kt`, `ProfileScreen.kt`, `ProfileRoute.kt`, English and
Arabic strings, a ViewModel test, a Robolectric screen test, and it appends
`include(":feature:profile")` to `settings.gradle.kts`. It refuses to overwrite without
`--force`. The generated module compiles and its 5 tests pass (verified in this cycle — see
[13-repository-evidence](13-repository-evidence.md)).

## Step 2 — Model the state

Replace `items: List<String>` with the real domain type from `core:model`. Keep the derived
properties. Add every state the screen can be in:

```kotlin
@Immutable
data class ProfileUiState(
    val isLoading: Boolean = true,
    val profile: Profile? = null,
    val isSaving: Boolean = false,
    @param:StringRes val errorRes: Int? = null,
)
```

Rules: no `Context`, no `Drawable`, no `Uri` in state if it can be avoided; selection and form
drafts go to `SavedStateHandle` when losing them would be annoying.

## Step 3 — Write the ViewModel before the UI

- Constructor takes interfaces (`ProfileRepository`) and `SavedStateHandle`.
- `init` starts collecting; reads are `Flow`s.
- `onAction` is the only public mutator.
- Map failures to `errorRes` + a snackbar effect; never let an exception reach the UI.

Test it immediately with `MainDispatcherRule` + `runTest` (template already includes it).

## Step 4 — Build the stateless screen

Order inside the file:

1. `@Composable fun ProfileScreen(state, onAction, modifier)` — a `when` over the states.
2. One private composable per region (`ProfileHeader`, `ProfileForm`, `ProfileList`).
3. Previews at the bottom: phone light/dark, tablet, 200% font, Arabic.

Use only design-system components and tokens:

```kotlin
Column(Modifier.fillMaxSize()) {
    TopAppBar(title = { Text(stringResource(R.string.profile_title), Modifier.asHeading()) })
    when {
        state.isLoading -> LoadingState(stringResource(R.string.profile_loading))
        state.errorRes != null -> ErrorState(
            title = stringResource(R.string.profile_error),
            body = stringResource(state.errorRes),
            retryLabel = stringResource(R.string.profile_retry),
            onRetry = { onAction(ProfileAction.Retry) },
        )
        state.profile == null -> EmptyState(
            title = stringResource(R.string.profile_empty_title),
            body = stringResource(R.string.profile_empty_body),
        )
        else -> ProfileContent(state.profile, onAction)
    }
}
```

Hard rules:

- `state` and `onAction` only; no `viewModel()` inside the screen.
- No literal user-visible strings — `stringResource`/`pluralStringResource`.
- No `Color(0x…)`, no `fontSize = …sp`, no `padding(left/right)`.
- Text for user-generated content uses `ContentText` (bidi-safe), UI labels use `Text`.

## Step 5 — Wire the route

```kotlin
@Composable
fun ProfileRoute(
    modifier: Modifier = Modifier,
    viewModel: ProfileViewModel = viewModel(factory = profileViewModelFactory(repository)),
) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    ProfileScreen(state = state, onAction = viewModel::onAction, modifier = modifier)
}
```

In Navigation 3, create the ViewModel inside the `entry<ProfileKey>` block so it is scoped to the
entry and receives that entry's `SavedStateHandle`:

```kotlin
entry<ProfileKey> { key ->
    val viewModel: ProfileViewModel = viewModel(
        factory = viewModelFactory {
            initializer { ProfileViewModel(repository, createSavedStateHandle(), key.userId) }
        },
    )
    ProfileRoute(viewModel = viewModel)
}
```

## Step 6 — Add the destination and navigation

1. Define `@Serializable data class ProfileKey(val userId: String) : NavKey`.
2. Add `entry<ProfileKey> { … }` to the `entryProvider` in the app's `NavDisplay`.
3. Navigate by adding the key to the back stack; handle back with `onBack = { backStack.removeLastOrNull() }`.
4. In compact list-detail screens, prefer in-screen selection + `BackHandler` (as Threadline
   does) over a second destination — fewer states to keep in sync.

See [12-navigation](12-navigation.md).

## Step 7 — Strings and RTL from day one

- Add keys to `values/strings.xml`, translate to `values-ar/strings.xml` in the same PR.
- Use positional format specifiers (`%1$s`), plurals for counts (`plurals` with all Arabic forms).
- Use `start`/`end` padding and `Alignment.CenterStart`, `TextAlign.Start`.
- Test with `@Config(qualifiers = "ar-rSA-ldrtl-w411dp-h891dp-xxhdpi")`.

See [07-localization-rtl](07-localization-rtl.md).

## Step 8 — Previews that cover the matrix

```kotlin
@Preview(name = "Phone", device = "spec:width=411dp,height=891dp,dpi=420", showBackground = true)
@Preview(name = "Tablet", device = "spec:width=1280dp,height=800dp,dpi=240", showBackground = true)
@Composable
private fun ProfilePreview() { ThreadlineTheme { ProfileScreen(previewState(), {}) } }
```

Use `DevicePreviews`/`ThemePreviews`/`LargeFontPreview` from
`core/designsystem/previews/Previews.kt` for the full matrix without repeating annotations.

## Step 9 — Tests (minimum set)

| Test | Tool | Example |
|---|---|---|
| State machine | JUnit + coroutines-test + Turbine | `InboxViewModelTest` |
| Rendering & semantics | Robolectric + Compose test | `InboxScreenTest` |
| Pixels + accessibility | Roborazzi + ATF | `InboxScreenshotTest` |
| Static rules | `a11y_static_audit.py` | run in CI before Gradle |

Copy the three test files from `feature/inbox/src/test/` — they are the template's ancestors.

## Step 10 — Quality gate before "done"

```bash
python3 scripts/ui_ux/a11y_static_audit.py --root . --fail-on error
gradle :feature:profile:assembleDebug :feature:profile:testDebugUnitTest \
       :feature:profile:lintDebug -Probolectric.dependency.dir=/path/to/jars
```

- [ ] Builds; all tests green; lint has no errors.
- [ ] Every state has a preview and a test.
- [ ] Arabic strings complete; RTL screenshot recorded.
- [ ] Touch targets ≥ 48dp; headings and state descriptions present.
- [ ] Compose compiler report shows the new composables restartable + skippable.
- [ ] No new warnings in `lint-results-debug.txt`.

## Anti-patterns that fail review

- `AndroidView`/WebView for content that Compose can render natively.
- Business logic in composables (filtering, sorting, formatting rules).
- `LaunchedEffect(Unit) { viewModel.load() }` — load in `init` or expose an idempotent action.
- Passing `ViewModel` down into child composables.
- `collectAsState()` instead of `collectAsStateWithLifecycle()`.
- Hard-coded dimensions for text (breaks at 200% font scale) — use `sp` and flexible layouts.
