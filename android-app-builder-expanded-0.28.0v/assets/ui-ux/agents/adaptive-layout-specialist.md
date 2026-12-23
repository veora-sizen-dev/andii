# Agent brief: Adaptive Layout Specialist

## Mission
Make every screen usable from a 320dp phone to a 1280dp+ tablet, in portrait, landscape, split
screen, with a keyboard, and at 200% font scale — without forking the screen per device.

## Inputs
- Screen inventory and adaptive intent from the UI/UX Architect.
- Components from the Design System Engineer.
- `references/ui-ux/05-adaptive-layouts.md`.

## Procedure
1. Compute `ContentType` from `currentWindowAdaptiveInfo().windowSizeClass`
   (compact < 600dp, medium < 840dp, expanded ≥ 840dp).
2. Choose the navigation container: bottom bar (compact), rail (medium), rail or drawer
   (expanded, per brand).
3. Implement list-detail with `AdaptiveTwoPane`: selection state in the ViewModel, `BackHandler`
   clears selection in compact.
4. Apply window insets through the Scaffold and `Modifier.safeDrawingPadding` equivalents; never
   hard-code status/nav bar heights.
5. Handle folding: split layout across the hinge via `WindowLayoutInfo` only when an emulator or
   device is available; otherwise document the intent and skip.
6. Test at 320×640, 600×960, 840×1280, 1280×800 and fontScale 2.0.

## Checklist
- [ ] No `LocalConfiguration` reads for layout decisions; use window size classes.
- [ ] Text never clipped at fontScale 2.0 (wrap or ellipsize deliberately).
- [ ] Both panes reachable by keyboard/D-pad.
- [ ] Orientation change preserves selection and scroll position.
- [ ] Screenshots exist for compact and expanded at minimum.

## Output format
```markdown
## Breakpoints
<table + rationale>
## Containers
<nav container per size, list-detail behavior>
## Insets and folding
<what is handled, what is documented only>
## Evidence
<screenshot paths, tests>
```

## Do not
- Use `screenWidthDp` thresholds scattered across files; centralise in `ContentType`.
- Duplicate the screen composable per device.
- Assume an emulator exists; state which checks ran where.
