# Phone, tablet, split-screen, and foldable layouts

Use window size classes or the existing Threadline `ContentType` breakpoints (compact < 600dp, medium 600–839dp, expanded ≥ 840dp). Derive adaptive state at the window/app boundary and pass it down; do not base pane layout on a composable's global `LocalConfiguration`.

- Compact: bottom navigation, one primary pane, detail replaces list on selection.
- Medium: navigation rail when useful; list-detail may split if both panes retain usable minimum widths.
- Expanded: rail or permanent drawer, capped readable content width, list-detail or supporting-pane layout.
- Foldables: inspect `WindowLayoutInfo`/display features. Split only when the hinge/separating feature supports it; never place a button, text field, or other interactive control across the hinge.
- Split-screen and freeform: measure actual pane width with `BoxWithConstraints`; size classes alone are not enough.
- Large text/RTL/accessibility: test 200% font scale, Arabic RTL, keyboard/focus, TalkBack semantics, and touch targets in every layout mode.

Reuse Threadline's `AdaptiveTwoPane`, `ContentType`, state views, and screenshot conventions before introducing Material 3 Adaptive dependencies. Add `androidx.compose.material3.adaptive` only when its pinned version is compatible with the existing Compose BOM and the project needs its pane scaffolding/state restoration.
