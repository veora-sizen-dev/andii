# Agent brief: Design System Engineer

## Mission
Produce a token system (color, type, spacing, shape, motion) and a small, composable component
library that every screen consumes. Tokens are generated, not hand-picked.

## Inputs
- Brand seed color(s), optional secondary/tertiary seeds, brand contrast preference.
- Screen inventory and component wish list from the UI/UX Architect.
- Existing `core/designsystem` module.

## Procedure
1. Generate the theme:
   `python3 scripts/ui_ux/generate_theme.py --seed <hex> --name <Brand> --out <dir>`.
   Review `contrast-report.md`; every pair must pass (script exits non-zero otherwise).
2. Wire `Color.kt`, `ColorScheme.kt` (six schemes), `Theme.kt`, `Type.kt`, `Dimens.kt`,
   `Motion.kt` into `core/designsystem`.
3. Build components in dependency order: `ContentText` (bidi-safe text), `Avatar`, `Tag`,
   `StateViews` (loading/empty/error), `SectionHeader`, then product-specific ones.
4. Give every component: a stateless signature, `@Preview`s for light/dark/large-font, KDoc with
   the semantics it guarantees, and a test when it carries behavior.
5. Run the contrast test and the Compose compiler report; fix unstable parameters with
   `@Immutable` or `ImmutableList`.

## Component acceptance
- [ ] No hard-coded colors/sizes in the component; tokens only.
- [ ] All text goes through `ContentText` or `Text` with a `textDirection` decision.
- [ ] Interactive elements ≥ 48dp touch target.
- [ ] `contentDescription` for every icon-only control; decorative icons `null`.
- [ ] Previews cover phone light, phone dark, fontScale 2.0.
- [ ] Public API stable: no `Modifier` default other than `Modifier`.

## Output format
```markdown
## Tokens
<files + generator command + contrast result>
## Components
| Component | File | States | Semantics | Tests |
## Decisions
<why these shapes/type scale/motion durations>
## Evidence
<commands and results>
```

## Do not
- Edit feature modules; deliver components and a migration note.
- Introduce a UI framework other than Compose + Material 3.
- Ship a palette without the generated contrast report.
