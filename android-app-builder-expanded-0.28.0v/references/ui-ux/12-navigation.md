# 12 · Navigation 3 for Compose-first apps

Navigation 3 (`androidx.navigation3`, `1.2.2` in this pack) replaces the fragment-oriented
NavController with an explicit, observable back stack: a `SnapshotStateList<NavKey>` that the UI
renders. It fits UDF: navigation becomes state, not a side effect.

## Core pieces

| Piece | Artifact | Role |
|---|---|---|
| `NavKey` | `navigation3-runtime` | Marker interface for destinations; implement it on `@Serializable` data classes |
| `rememberNavBackStack(startKey)` | `navigation3-runtime` | Back stack saved across config change/process death |
| `NavDisplay` | `navigation3-ui` | Renders the top entry (and transitions) |
| `entryProvider { entry<Key> { … } }` | `navigation3-runtime` | Maps keys to composables |
| `rememberViewModelStoreNavEntryDecorator()` | `lifecycle-viewmodel-navigation3` | Entry-scoped ViewModelStore |
| `rememberSaveableStateHolderNavEntryDecorator()` | `navigation3-runtime` | Saves per-entry UI state |

## The app pattern (Threadline)

```kotlin
@Serializable
data class InboxKey(val filter: InboxFilter = InboxFilter.All) : NavKey

@Composable
fun ThreadlineApp(repository: MessageRepository, contentType: ContentType = rememberContentType()) {
    val backStack = rememberNavBackStack(InboxKey(InboxFilter.All))
    val current = backStack.lastOrNull() as? InboxKey ?: InboxKey(InboxFilter.All)

    Scaffold(bottomBar = { if (!contentType.isTwoPane) ThreadlineNavigationBar(current.filter, ::navigate) }) {
        Row(Modifier.padding(it)) {
            if (contentType.isTwoPane) ThreadlineNavigationRail(current.filter, ::navigate)
            NavDisplay(
                backStack = backStack,
                onBack = { backStack.removeLastOrNull() },
                entryDecorators = listOf(
                    rememberSaveableStateHolderNavEntryDecorator(),
                    rememberViewModelStoreNavEntryDecorator(),
                ),
                entryProvider = entryProvider {
                    entry<InboxKey> { key ->
                        InboxRoute(filter = key.filter, contentType = contentType, repository = repository)
                    }
                },
            )
        }
    }
}

private fun NavBackStack<NavKey>.navigateTo(key: InboxKey) {
    removeAll { it is InboxKey }   // top-level tabs never stack
    add(key)
}
```

Details that matter:

- **Keys are serializable.** `rememberNavBackStack` persists them with `SavedState`; a non-
  serializable key crashes on process death.
- **Arguments live in the key** (`InboxKey(filter)`), not in a ViewModel singleton. Each tab gets
  its own entry → its own ViewModel and `SavedStateHandle`.
- **Top-level tabs replace, they do not stack** (`removeAll` + `add`), mirroring Jetchat's
  `openConversation`.
- **`onBack` is explicit**: pop the list; Navigation 3 does not guess.
- **Entry decorators are required** for per-entry ViewModels/state; without them, ViewModels are
  shared across destinations.

## Entry-scoped ViewModels

Inside `entry<Key>`:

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

`createSavedStateHandle()` (extension on `CreationExtras`, `lifecycle-viewmodel-savedstate`) gives
the ViewModel a handle scoped to that entry — the inbox restores its selected message after
process death this way. With Hilt, use `hiltViewModel()` inside the entry; the Hilt integration
provides the same scoping.

## Compact list-detail: selection vs destination

Two valid models:

| Model | When | Back handling |
|---|---|---|
| Selection inside one screen | detail is a preview of the same data, deep links are not needed | `BackHandler` clears selection (Threadline) |
| Detail destination | detail has its own deep link, arguments, or actions | `backStack.add(DetailKey(id))`, pop on back |

Do not mix both for the same pair of screens — the back stack and the selection state drift.

## Transitions

`NavDisplay` animates between entries by default (fade/slide). Customise per key with the
`transitionSpec`/`popTransitionSpec` parameters if the brand needs it, keep durations ≤ 400ms and
test predictive back. Shared-element transitions between destinations use
`SharedTransitionLayout` around `NavDisplay` and `Modifier.sharedElement` in both screens.

## Deep links

Navigation 3 is a runtime library; URI handling is app code:

1. Parse the intent URI into a `NavKey` (`navDeepLink { uriPattern = … }` helpers exist in the
   `navigation3-runtime` deep-link artifacts; otherwise map manually).
2. Build the back stack for the target (synthetic parent) so back behaves as if the user walked
   there: `rememberNavBackStack(InboxKey(), MessageKey(id))`.
3. Validate arguments before adding the key; unknown ids → inbox, not a crash.

## State restoration checklist

- [ ] Every key is `@Serializable` and implements `NavKey`.
- [ ] ViewModels are created inside `entry<…>` with `createSavedStateHandle()`.
- [ ] Selection/filter/scroll state either in the key, the `SavedStateHandle`, or
      `rememberSaveable`.
- [ ] `onBack` pops exactly one entry.
- [ ] Top-level tab switches do not grow the stack.
- [ ] Process death (`adb shell am kill`) restores the same screen and selection.

## Testing navigation

Threadline tests the real `NavDisplay` under Robolectric: tab switch changes the visible list,
starring a message makes it appear in the starred tab, compact row click shows the detail and the
back arrow returns to the list, expanded windows show the rail plus two panes. Because the graph
is just a list + composables, there is no mock navigation controller.

## Migration note

From Navigation Compose 2.x: keep the same route strings as serializable keys first, move
`NavHost` to `NavDisplay`, replace `navController.navigate(route)` with `backStack.add(key)` and
`popBackStack()` with `removeLastOrNull()`, then delete the `NavController` from ViewModels.
Navigation 3 is still evolving; pin the version and re-read the release notes before upgrading.
