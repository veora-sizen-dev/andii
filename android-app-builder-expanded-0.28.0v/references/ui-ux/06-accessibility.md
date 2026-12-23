# 06 · Accessibility: semantics, ATF and the two gates

Accessibility is a build gate in this pack, not a phase. There are two layers:

1. **Static** — `scripts/ui_ux/a11y_static_audit.py` scans Kotlin/XML before compilation
   (unlabelled icon buttons, left/right padding, missing `supportsRtl`, non-positional format
   strings, missing translations, hard-coded colors/sizes).
2. **Runtime** — Robolectric + Roborazzi + the Accessibility Test Framework run on the real
   semantics tree and fail the build on Error-level findings.

## Semantics patterns

| Pattern | Code | Why |
|---|---|---|
| Heading | `Modifier.asHeading()` on screen/section titles | TalkBack heading navigation |
| State | `Modifier.stateDescription("Unread")` | Announces state without changing the label |
| Decorative | `Modifier.decorative()` on dots, dividers, icons with no meaning | Removes noise |
| Merge row | `Modifier.semantics(mergeDescendants = true)` on a clickable row | One swipe per row, one click target |
| Label a button | `Icon(contentDescription = stringResource(...))` inside `IconButton` | No "unlabelled button" |
| Live region | `Modifier.semantics { liveRegion = LiveRegionMode.Polite }` on loading | Announces async content |
| Custom action | `Modifier.semantics { customActions = listOf(CustomAccessibilityAction(...)) }` | Exposes swipe actions (archive, delete) |

Threadline examples: `InboxScreen.kt` (row merge + state description, star button label),
`StateViews.kt` (live region, heading), `Semantics.kt` (the helpers).

## Touch targets

Material components enforce a 48dp *touch target* even when their layout is 40dp (IconButton).
In tests, measure `SemanticsNode.touchBoundsInRoot`, not `size`:

```kotlin
val nodes = composeRule.onAllNodes(hasClickAction()).fetchSemanticsNodes()
nodes.forEach { node ->
    assertThat(node.touchBoundsInRoot.width).isAtLeast(minPx)
    assertThat(node.touchBoundsInRoot.height).isAtLeast(minPx)
}
```

For custom clickables add `Modifier.minimumInteractiveComponentSize()` (and a visible 48dp
affordance). Never shrink an icon button below 48dp to make a toolbar fit — use an overflow menu.

## What the Accessibility Test Framework checks

The ATF artifact (`com.google.android.apps.common.testing.accessibility.framework:accessibility-test-framework:2.1`,
Apache-2.0) ships these checks; `AccessibilityCheckPreset.LATEST` enables the current set:

| Check | Catches |
|---|---|
| `SpeakableTextPresentCheck` | Clickable node with no text/description |
| `DuplicateSpeakableTextCheck` | Two nodes announcing the same thing |
| `DuplicateClickableBoundsCheck` | Overlapping click targets |
| `TouchTargetSizeCheck` | Targets below 48dp |
| `TextContrastCheck` | Text below 4.5:1 (3:1 large) against its background |
| `ImageContrastCheck` | Icons/foreground images below 3:1 |
| `TextSizeCheck` | Text smaller than 12sp (with exceptions) |
| `TraversalOrderCheck` | Focus order that does not match visual order |
| `EditableContentDescCheck` | contentDescription on editable fields |
| `ClickableSpanCheck` | Links inside text without a role |
| `LinkPurposeUnclearCheck` | "click here"-style links |
| `RedundantDescriptionCheck` | "Image of …" duplication |
| `UnexposedTextCheck` | Visible text missing from semantics |
| `ClassNameCheck` | Wrong widget class exposed |

### Wiring it into Roborazzi

```kotlin
composeRule.onRoot().checkRoboAccessibility(
    roborazziATFAccessibilityCheckOptions = RoborazziATFAccessibilityCheckOptions(
        failureLevel = CheckLevel.Error,
        checker = RoborazziATFAccessibilityChecker(preset = AccessibilityCheckPreset.LATEST),
    ),
)
composeRule.onRoot().captureRoboImage("src/test/screenshots/inbox_phone_light.png")
```

Run the checks *before* capturing so failures include the image path. Run on every device
qualifier and both themes — contrast failures often only appear in dark mode.

### Suppressions

Suppress narrowly and with a reason: pass `suppressions = listOf(… )` to
`RoborazziATFAccessibilityChecker` (or use `AccessibilityCheckResultUtils` matchers) for known
false positives, e.g. decorative text inside a custom-drawn chart. A suppression list longer than
three entries is a design smell.

## Manual checks that automation cannot replace

- TalkBack pass: swipe through the screen, confirm reading order, headings, actions and that the
  selected/unread state is announced.
- Switch access: every action reachable without touch gestures.
- 200% font scale + display size: no clipped text, no overlapping controls (Threadline records a
  screenshot at 2.0).
- Color blindness: do not encode meaning in color alone (unread = bold + dot + state description).
- Reduced motion: animations snap (see [08-motion](08-motion.md)).

## CI gates

```bash
python3 scripts/ui_ux/a11y_static_audit.py --root . --fail-on error
gradle testDebugUnitTest -Probolectric.dependency.dir=/path/to/jars   # includes ATF
gradle lintDebug                                                       # LocalContextGetResourceValueCall etc.
```

`lintDebug` catches Compose-specific accessibility/quality rules (unlabelled buttons via
`ContentDescription`, `LocalContextGetResourceValueCall`, `ModifierParameter`, …). Fix the
findings; do not baseline them.

## Checklist

- [ ] Every icon-only button has a contentDescription or is `decorative()` inside a labelled row.
- [ ] Clickable rows merge descendants and expose state via `stateDescription`.
- [ ] Screen and section titles are headings.
- [ ] Loading is a polite live region.
- [ ] All targets ≥ 48dp (`touchBoundsInRoot`).
- [ ] Contrast passes in light and dark, all contrast levels.
- [ ] Text scales to 200% without clipping.
- [ ] ATF Error level is clean on phone + tablet + RTL screenshots.
- [ ] Static audit reports 0 errors.
