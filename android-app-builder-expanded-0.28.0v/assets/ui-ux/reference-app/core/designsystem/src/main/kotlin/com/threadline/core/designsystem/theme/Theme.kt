// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.designsystem.theme

import android.os.Build
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.ui.platform.LocalContext

/**
 * Contrast preference. The generator emits three tuned schemes per mode (contrast levels
 * 0.0 / 0.5 / 1.0 in the Material color spec); high contrast raises the separation between
 * text and surfaces beyond WCAG AA.
 */
enum class ThreadlineContrast { Standard, Medium, High }

/**
 * Root theme for Threadline.
 *
 * Layer order (cheapest override wins):
 * 1. Explicit [colorScheme] – used by screenshot tests and design reviews.
 * 2. Android 12+ dynamic color when [dynamicColor] is true (user wallpaper).
 * 3. Generated brand schemes, produced by `scripts/ui_ux/generate_theme.py` from the seed
 *    `#00696D` and the M3 color spec, honouring [contrast].
 *
 * Design-token composition locals ([LocalSpacing], [LocalMotion]) are installed here so
 * every component reads spacing/motion from one source of truth instead of hard-coding dp.
 */
@Composable
fun ThreadlineTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    dynamicColor: Boolean = true,
    contrast: ThreadlineContrast = ThreadlineContrast.Standard,
    content: @Composable () -> Unit,
) {
    val context = LocalContext.current
    val colorScheme = when {
        dynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S -> {
            // Dynamic color has no contrast-level variant in Compose; the system palette
            // already reflects the user's wallpaper contrast settings.
            if (darkTheme) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        }

        else -> brandColorScheme(darkTheme = darkTheme, contrast = contrast)
    }
    ThreadlineTheme(colorScheme = colorScheme, content = content)
}

/** Theme entry point with an explicit scheme – deterministic for previews and tests. */
@Composable
fun ThreadlineTheme(
    colorScheme: ColorScheme,
    content: @Composable () -> Unit,
) {
    CompositionLocalProvider(
        LocalSpacing provides Spacing(),
        LocalMotion provides MotionTokens(),
    ) {
        MaterialTheme(
            colorScheme = colorScheme,
            typography = ThreadlineTypography,
            shapes = ThreadlineShapes,
            content = content,
        )
    }
}

/** Pure mapping from (mode, contrast) to a generated scheme; unit-testable without Compose. */
internal fun brandColorScheme(darkTheme: Boolean, contrast: ThreadlineContrast): ColorScheme =
    when (contrast) {
        ThreadlineContrast.Standard -> if (darkTheme) DarkColorScheme else LightColorScheme
        ThreadlineContrast.Medium ->
            if (darkTheme) DarkMediumContrastColorScheme else LightMediumContrastColorScheme
        ThreadlineContrast.High ->
            if (darkTheme) DarkHighContrastColorScheme else LightHighContrastColorScheme
    }

/** Accessors for Threadline design tokens: `ThreadlineTheme.spacing.md`. */
object ThreadlineTheme {
    val spacing: Spacing
        @Composable @ReadOnlyComposable get() = LocalSpacing.current

    val motion: MotionTokens
        @Composable @ReadOnlyComposable get() = LocalMotion.current
}
