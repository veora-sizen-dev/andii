# 04 · Design tokens: color, type, spacing, shape, motion

## Principles

1. **One source of truth per token family.** Colors come from the generator; type/shape/spacing/
   motion live in `core/designsystem/theme/`. Screens never invent values.
2. **Semantic roles, not hex values.** Use `MaterialTheme.colorScheme.primary`, not `#00696D`.
3. **Contrast is a build artifact, not a review comment.** The generator emits a WCAG report and
   a JVM test asserts it on the generated Kotlin.
4. **Dynamic color is an enhancement, not the design.** The brand palette is the fallback and the
   screenshot baseline; dynamic color is opt-in per theme call.

## Color: generating a Material 3 palette

```bash
python3 scripts/ui_ux/generate_theme.py \
    --seed "#00696D" --name Threadline \
    --package com.example.core.designsystem.theme \
    --out app/src/main/kotlin/com/example/core/designsystem/theme
```

Outputs:

| File | Content |
|---|---|
| `Color.kt` | Tonal palettes (primary/secondary/tertiary/neutral/neutralVariant/error) at M3 tone stops |
| `ColorScheme.kt` | Six `ColorScheme`s: light/dark × standard (0.0), medium (0.5), high (1.0) contrast |
| `color-tokens.json` | Machine-readable roles for design tools and audits |
| `contrast-report.md` | 96 role pairs with ratios and pass/fail |
| `preview.html` | Swatch sheet for designers |

The engine (`scripts/ui_ux/material_color.py`) is a dependency-free port of Material Color
Utilities' HCT/CAM16 pipeline: sRGB ↔ XYZ ↔ CAM16 ↔ HCT, tone from L*, chroma clamping with
gamut mapping by binary search on J*.

**Parity with the official TypeScript implementation** (material-color-utilities 0.4.0, run via
node in this cycle): 94.1% of 4,440 role colors (12 seeds × 2 modes × 5 contrast levels × 37
roles) are within ±2 sRGB channels; the worst delta is 33 at gamut-boundary tones where the
binary search converges on a different in-gamut J*. The test
`tests/test_material_color.py::test_mcu_parity` records this and fails if it regresses.

### Contrast levels

Material 3 defines contrast as a continuous parameter; the generator emits the three levels apps
actually expose (standard/medium/high). The theme maps them:

```kotlin
enum class ThreadlineContrast { Standard, Medium, High }

@Composable
fun ThreadlineTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    dynamicColor: Boolean = true,
    contrast: ThreadlineContrast = ThreadlineContrast.Standard,
    content: @Composable () -> Unit,
) { /* dynamic color on S+, brand schemes otherwise */ }
```

`ColorSchemeContrastTest` asserts 4.5:1 for 12 text pairs and 3:1 for 4 UI pairs on all six
schemes (96 assertions), and that high contrast is never worse than standard.

### Dynamic color

```kotlin
val colorScheme = when {
    dynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S ->
        if (darkTheme) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
    else -> brandColorScheme(darkTheme, contrast)
}
```

Rules: keep `dynamicColor = false` in screenshot tests and previews; brand containers must still
meet contrast because dynamic color can be rejected by users/OEMs. Material 3 dynamic color does
not expose a contrast parameter in Compose — the system palette already reflects the wallpaper.

## Typography

The full M3 type scale lives in `theme/Type.kt` (15 styles, spec sizes/line heights/tracking,
platform font). Rules:

- Use `MaterialTheme.typography.*`; no `fontSize = 14.sp` in features (lint rule THM002).
- Line height matters more than size for Arabic and other scripts with tall ascenders — keep the
  M3 line heights instead of shrinking them.
- Font scale must work at 200%: no fixed-height rows around text.

## Spacing

```kotlin
@Immutable
data class Spacing(
    val none: Dp = 0.dp, val xxs: Dp = 2.dp, val xs: Dp = 4.dp, val sm: Dp = 8.dp,
    val md: Dp = 12.dp, val lg: Dp = 16.dp, val xl: Dp = 24.dp, val xxl: Dp = 32.dp,
    val huge: Dp = 48.dp,
) { fun gutter(compact: Boolean): Dp = if (compact) lg else xl }
```

Provided through `LocalSpacing` and read as `ThreadlineTheme.spacing.md`. An 8dp grid with 4dp
and 12dp steps covers dense rows without inventing values.

## Shape

M3 shape scale: 4 / 8 / 12 / 16 / 28dp (`ThreadlineShapes`). Tags use `small`, cards `medium`,
bottom sheets `extraLarge`.

## Motion tokens

See [08-motion](08-motion.md). Durations (50–600ms) and four easing curves live in
`theme/Motion.kt` and respect the system "remove animations" setting.

## Naming and governance

- Token names mirror Material roles (`onSurfaceVariant`, `surfaceContainerHigh`) so designers and
  Compose code speak the same language.
- Add a brand token only when a role cannot express it; document it in this file and in
  `color-tokens.json`.
- Regenerate, don't hand-edit `Color.kt`/`ColorScheme.kt` — the header says so and CI can diff.

## Validation commands

```bash
python3 -m pytest tests/test_material_color.py -q           # engine + parity
gradle :core:designsystem:testDebugUnitTest                  # generated Kotlin contrast
python3 scripts/ui_ux/generate_theme.py --seed "#00696D" --out /tmp/t && diff -r /tmp/t <theme dir>
```

## Known limits

- The engine targets sRGB; Display P3 output is not implemented (Compose `Color` supports wide
  gamut, the generator does not).
- Material Color Utilities' newer ColorSpec 2025 has additional roles (e.g. fixed colors); this
  generator emits the 2021 role set plus the M3 Compose 2025 surface containers.
- Contrast report covers role pairs, not images or gradients; those need pixel-level checks
  (ATF `ImageContrastCheck` in the screenshot suite).
