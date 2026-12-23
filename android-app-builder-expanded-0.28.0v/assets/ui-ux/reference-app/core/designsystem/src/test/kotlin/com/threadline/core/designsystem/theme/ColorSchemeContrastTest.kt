// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.designsystem.theme

import androidx.compose.material3.ColorScheme
import androidx.compose.ui.graphics.Color
import com.google.common.truth.Truth.assertWithMessage
import org.junit.Test
import kotlin.math.max
import kotlin.math.min
import kotlin.math.pow

/**
 * Validates the *generated Kotlin* color schemes, not the Python model that produced them:
 * if `generate_theme.py` or a hand edit breaks a role, this test fails before anything ships.
 *
 * Thresholds follow WCAG 2.2: 4.5:1 for body text, 3:1 for large text/icons/UI components.
 */
class ColorSchemeContrastTest {

    private data class RolePair(
        val fg: String,
        val bg: String,
        val min: Double,
        val pick: (ColorScheme) -> kotlin.Pair<Color, Color>,
    )

    private fun pair(
        fg: String,
        bg: String,
        min: Double,
        fgColor: (ColorScheme) -> Color,
        bgColor: (ColorScheme) -> Color,
    ) = RolePair(fg, bg, min) { scheme -> fgColor(scheme) to bgColor(scheme) }

    private val textPairs = listOf(
        pair("onPrimary", "primary", 4.5, { it.onPrimary }, { it.primary }),
        pair("onPrimaryContainer", "primaryContainer", 4.5, { it.onPrimaryContainer }, { it.primaryContainer }),
        pair("onSecondary", "secondary", 4.5, { it.onSecondary }, { it.secondary }),
        pair("onSecondaryContainer", "secondaryContainer", 4.5, { it.onSecondaryContainer }, { it.secondaryContainer }),
        pair("onTertiary", "tertiary", 4.5, { it.onTertiary }, { it.tertiary }),
        pair("onTertiaryContainer", "tertiaryContainer", 4.5, { it.onTertiaryContainer }, { it.tertiaryContainer }),
        pair("onError", "error", 4.5, { it.onError }, { it.error }),
        pair("onErrorContainer", "errorContainer", 4.5, { it.onErrorContainer }, { it.errorContainer }),
        pair("onSurface", "surface", 4.5, { it.onSurface }, { it.surface }),
        pair("onSurfaceVariant", "surface", 4.5, { it.onSurfaceVariant }, { it.surface }),
        pair("onBackground", "background", 4.5, { it.onBackground }, { it.background }),
        pair("inverseOnSurface", "inverseSurface", 4.5, { it.inverseOnSurface }, { it.inverseSurface }),
    )

    private val uiPairs = listOf(
        pair("outline", "surface", 3.0, { it.outline }, { it.surface }),
        pair("primary", "surface", 3.0, { it.primary }, { it.surface }),
        pair("error", "surface", 3.0, { it.error }, { it.surface }),
        pair("onPrimary", "primary", 3.0, { it.onPrimary }, { it.primary }),
    )

    private val schemes: Map<String, ColorScheme> = mapOf(
        "light" to LightColorScheme,
        "dark" to DarkColorScheme,
        "lightMediumContrast" to LightMediumContrastColorScheme,
        "darkMediumContrast" to DarkMediumContrastColorScheme,
        "lightHighContrast" to LightHighContrastColorScheme,
        "darkHighContrast" to DarkHighContrastColorScheme,
    )

    @Test
    fun `every generated scheme meets WCAG contrast thresholds`() {
        val failures = mutableListOf<String>()
        var checked = 0
        schemes.forEach { (name, scheme) ->
            (textPairs + uiPairs).forEach { pair ->
                val (fg, bg) = pair.pick(scheme)
                val ratio = contrastRatio(fg, bg)
                checked++
                if (ratio + 1e-9 < pair.min) {
                    failures += "$name: ${pair.fg} on ${pair.bg} = ${"%.2f".format(ratio)} < ${pair.min}"
                }
            }
        }
        assertWithMessage("WCAG failures in generated schemes").that(failures).isEmpty()
        assertWithMessage("pair count").that(checked).isEqualTo(schemes.size * 16)
    }

    @Test
    fun `brand scheme mapping honours mode and contrast`() {
        assertWithMessage("light standard")
            .that(brandColorScheme(darkTheme = false, contrast = ThreadlineContrast.Standard))
            .isEqualTo(LightColorScheme)
        assertWithMessage("dark high")
            .that(brandColorScheme(darkTheme = true, contrast = ThreadlineContrast.High))
            .isEqualTo(DarkHighContrastColorScheme)
        assertWithMessage("light medium")
            .that(brandColorScheme(darkTheme = false, contrast = ThreadlineContrast.Medium))
            .isEqualTo(LightMediumContrastColorScheme)
    }

    @Test
    fun `high contrast schemes are at least as legible as standard ones`() {
        val standard = contrastRatio(LightColorScheme.onSurface, LightColorScheme.surface)
        val high = contrastRatio(LightHighContrastColorScheme.onSurface, LightHighContrastColorScheme.surface)
        assertWithMessage("high contrast onSurface/surface ($high) vs standard ($standard)")
            .that(high)
            .isAtLeast(standard)
    }

    private fun contrastRatio(a: Color, b: Color): Double {
        val la = relativeLuminance(a)
        val lb = relativeLuminance(b)
        return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)
    }

    private fun relativeLuminance(color: Color): Double {
        fun channel(value: Float): Double {
            val c = value.toDouble()
            return if (c <= 0.03928) c / 12.92 else ((c + 0.055) / 1.055).pow(2.4)
        }
        return 0.2126 * channel(color.red) + 0.7152 * channel(color.green) + 0.0722 * channel(color.blue)
    }
}
