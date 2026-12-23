# 03 · Component guidance (Material 3 + Compose)

## Selection table

| Need | Use | Avoid |
|---|---|---|
| Primary action | `Button` | Custom `clickable` boxes |
| Secondary/tertiary | `OutlinedButton`, `TextButton` | `Button` with grey colors |
| Icon-only action | `IconButton` + labelled `Icon` | `Icon` with `clickable` |
| Toggle filters | `FilterChip` | `Tag` with click |
| Static label | `Tag` (design system) | `AssistChip` (implies action) |
| Navigation between top-level areas | `NavigationBar` (compact) / `NavigationRail` (wide) | Custom bottom bars |
| Screen title + actions | `TopAppBar` (or `MediumTopAppBar` when scrolling) | Custom Row with Text |
| Lists | `LazyColumn` with stable `key` | `Column` + `verticalScroll` for >20 items |
| Loading | `LoadingState` (design system) | Spinner without label |
| Empty/error | `EmptyState` / `ErrorState` | Blank screen |
| Dialogs | `AlertDialog` / `BasicAlertDialog` | Full-screen routes for confirmations |

## Component anatomy used by this pack

### List row with a trailing action

`MessageRow` in `feature/inbox/.../InboxScreen.kt` is the reference:

```kotlin
Surface(
    onClick = onClick,
    modifier = Modifier.fillMaxWidth().semantics(mergeDescendants = true) {
        if (message.unread) stateDescription = unreadLabel
    },
    color = if (selected) MaterialTheme.colorScheme.secondaryContainer
            else MaterialTheme.colorScheme.surface,
) {
    Row(Modifier.padding(horizontal = 16.dp, vertical = 12.dp)) {
        Box { Avatar(message.sender, size = 40.dp); UnreadDot() }   // dot is decorative
        Column(Modifier.weight(1f)) {
            Row { ContentText(sender, weight(1f)); Text(relativeTime) }
            ContentText(subject, maxLines = 1)
            ContentText(preview, maxLines = 2)
            Labels()
        }
        IconButton(onClick = onToggleStar) { Icon(Star, contentDescription = starLabel) }
    }
}
```

Why it works: one merged accessibility node with a state description, a real labelled button
inside it (Material expands its touch target to 48dp), content text that survives RTL, and a
selected background from a semantic color role.

### Tag

```kotlin
Surface(shape = MaterialTheme.shapes.small, color = secondaryContainer, contentColor = onSecondaryContainer) {
    Text(text, Modifier.padding(horizontal = 8.dp, vertical = 2.dp), style = labelSmall)
}
```

Non-interactive by design; if it must be tappable, use `AssistChip`/`FilterChip` so the touch
target and semantics come from Material.

### Avatar

Initials-based, decorative by default (`clearAndSetSemantics {}`), optionally labelled when it is
the only place a person is named. Sizes 40dp (row) and 48dp (detail).

### State views

`LoadingState` sets `liveRegion = Polite` so TalkBack announces progress; `EmptyState` marks its
title as a heading and keeps the icon decorative; `ErrorState` is `EmptyState` with a warning
icon and a Retry button. All three take strings from the caller — the design system never owns
feature copy.

## Semantics helpers

`core/ui/Semantics.kt` gives greppable modifiers:

```kotlin
Modifier.asHeading()              // heading()
Modifier.decorative()             // clearAndSetSemantics { }
Modifier.stateDescription("Unread")
```

Use them instead of inline `semantics { }` blocks so accessibility code review is a `rg` away.

## Text: UI labels vs user content

- UI labels (`stringResource`) → Material `Text`. They are localized and follow layout direction.
- User content (names, subjects, messages) → `ContentText` from the design system, which sets
  `TextDirection.Content` so an English sentence inside an Arabic screen keeps its own direction.

This is the difference between `?review the breakpoints` and `review the breakpoints?` in an RTL
screenshot; see [07-localization-rtl](07-localization-rtl.md).

## Sizing rules

| Token | Value | Use |
|---|---|---|
| Touch target | ≥ 48dp | every clickable |
| Row vertical padding | 12dp | dense lists |
| Screen gutter | 16dp compact / 24dp expanded | via `Spacing.gutter(compact)` |
| Icon in row | 24dp | `Icon` default |
| Avatar | 40/48dp | list/detail |
| Divider inset | 72dp start | aligns with text after avatar |

Never hard-code text sizes; use `MaterialTheme.typography`. At 200% font scale a row grows
vertically — that is correct, and the screenshot test records it.

## Composition rules

- Prefer slots (`content: @Composable () -> Unit`) over boolean flags (`showIcon: Boolean`).
- Keep components stateless; hoist state to the screen or ViewModel.
- One component per file when it has semantics or tests of its own.
- Provide a preview for every public component (the design system files do).
- Do not wrap Material components just to rename parameters; wrap only to add policy
  (tokens, semantics, error handling).

## When to build vs reuse

Build a design-system component when at least two features need the same visual + semantics
contract (tags, avatars, state views). Otherwise keep it private to the feature. Every promoted
component needs a preview, a semantics test and a line in this document.

Next: [04-design-tokens](04-design-tokens.md).
