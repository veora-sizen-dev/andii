# 05 · Responsive and adaptive layouts

## Breakpoints

Use the Material 3 window size classes: **compact < 600dp**, **medium 600–839dp**, **expanded
≥ 840dp**. Compute the class once at the app root and pass it down — do not re-read
`LocalConfiguration` in every composable (previews and tests must be able to force a size).

```kotlin
enum class ContentType {
    Compact, Medium, Expanded;
    val isTwoPane: Boolean get() = this != Compact
    companion object {
        fun fromWidth(width: Dp): ContentType = when {
            width < 600.dp -> Compact
            width < 840.dp -> Medium
            else -> Expanded
        }
    }
}

@Composable @ReadOnlyComposable
fun rememberContentType(): ContentType = ContentType.fromWidth(LocalConfiguration.current.screenWidthDp.dp)
```

`ContentType.fromWidth` is pure and unit-testable; `rememberContentType` is the window-level
read. Threadline uses this instead of `material3-window-size-class` to keep the dependency graph
small, but the breakpoints are identical — swap in `calculateWindowSizeClass()` if the project
already uses it.

## List-detail without a library

`core/ui/AdaptiveTwoPane.kt`:

```kotlin
@Composable
fun AdaptiveTwoPane(
    contentType: ContentType,
    list: @Composable () -> Unit,
    detail: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    expandedListWidth: Dp = 360.dp,
) {
    if (!contentType.isTwoPane) { Box(modifier.fillMaxSize()) { list() }; return }
    BoxWithConstraints(modifier.fillMaxSize()) {
        val listWidth = when (contentType) {
            ContentType.Medium -> minOf(320.dp, maxWidth * 0.45f)
            else -> minOf(expandedListWidth, maxWidth * 0.4f)
        }
        Row(Modifier.fillMaxSize()) {
            Box(Modifier.width(listWidth).fillMaxHeight()) { list() }
            VerticalDivider()
            Box(Modifier.weight(1f).widthIn(min = 320.dp).fillMaxHeight()) { detail() }
        }
    }
}
```

`BoxWithConstraints` matters: inside split-screen the window can be narrower than its size class
suggests, so the list pane is capped by the *actual* width, not the nominal one.

Compact behaviour: selecting a row replaces the list with the detail and `BackHandler` clears the
selection. Two-pane behaviour: selection updates the detail pane in place.

If you can take the dependency, `androidx.compose.material3.adaptive:adaptive` +
`ListDetailPaneScaffold` gives you the same pattern with state restoration and predictive back.
The custom version above is what the reference app ships so it builds with the Compose BOM alone.

## Navigation container

| Window | Top-level navigation | Example |
|---|---|---|
| Compact | `NavigationBar` (bottom) | Threadline `ThreadlineNavigationBar` |
| Medium/Expanded | `NavigationRail` (side) | Threadline `ThreadlineNavigationRail` |
| Expanded with many destinations | Permanent `NavigationDrawer` | Reply (Compose Samples) |

The destinations are the same; only placement changes. Keep the selected tab in the back stack
(Threadline replaces the top-level key), so rotation preserves it.

## Folding devices

Compose Samples' Reply is the reference for foldables:

- Read `WindowLayoutInfo` and map `DisplayFeature`s to postures (`BookPosture`,
  `Separating`, `Tabletop`).
- Two-pane only when the hinge separates the panes; otherwise keep one pane and let the content
  flow across.
- Never place interactive controls across a hinge.

The reference app does not simulate a hinge (no emulator in this environment); the pattern is
documented here and validated upstream in Reply's tests.

## Insets

Edge-to-edge is the default on Android 15+. Rules used by Threadline:

- Call `enableEdgeToEdge()` in the activity.
- The `Scaffold` at the app root sets `contentWindowInsets = WindowInsets(0)` because the panes
  own top insets (`TopAppBar`) and the navigation component owns bottom insets.
- Lists get `contentPadding` that includes the navigation bar height (from `Scaffold`'s
  `innerPadding`) so the last row is not hidden.
- Never hard-code status bar heights.

## Large screens quality checklist

- [ ] No full-width text lines over ~80 characters; cap content width (`widthIn(max = 840.dp)`).
- [ ] Dialogs are not full-screen; use `Dialog`/`AlertDialog` on expanded.
- [ ] Camera/media apps: consider `fixedOrientation` false and resizable activity.
- [ ] App declares `android:resizeableActivity="true"` (default on modern targetSdks).
- [ ] Keyboard/mouse: focusable controls, hover states, `Modifier.focusable()` on custom rows.
- [ ] Multi-window: test at 320dp width; the layout must not crash or clip.

## Testing adaptive layouts

```kotlin
@Test @Config(qualifiers = "w1280dp-h800dp-mdpi")
fun expandedShowsTwoPanes() { /* assert list + placeholder */ }

@Test fun mediumUsesCappedList() { /* ContentType.Medium + width 700dp */ }
```

Plus screenshots per device (`w411dp`, `w700dp`, `w1280dp`) — Threadline records phone and tablet
baselines and the ATF runs on both.

## Common mistakes

- Using `LocalConfiguration.current.screenWidthDp` inside a pane (measures the window, not the pane).
- Hard-coding `Row(Modifier.weight(1f))` without a minimum width; the detail becomes unusable at 600dp.
- Two `Scaffold`s nested with default insets — double padding at the top and bottom.
- Ignoring font scale in breakpoint math: 200% text needs more vertical space, not a wider window.
