// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.designsystem.theme

import android.provider.Settings
import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.animation.core.Easing
import androidx.compose.runtime.Composable
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.remember
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/**
 * M3 motion tokens (duration in ms, easing curves) plus [MotionTokens.none] used when the
 * user disabled animations in system settings ("Remove animations" / animator scale 0).
 */
@Immutable
data class MotionTokens(
    val short1: Int = 50,
    val short2: Int = 100,
    val short3: Int = 150,
    val short4: Int = 200,
    val medium1: Int = 250,
    val medium2: Int = 300,
    val medium3: Int = 350,
    val medium4: Int = 400,
    val long1: Int = 450,
    val long2: Int = 500,
    val long4: Int = 600,
    val standard: Easing = CubicBezierEasing(0.2f, 0f, 0f, 1f),
    val emphasized: Easing = CubicBezierEasing(0.2f, 0f, 0f, 1f),
    val emphasizedDecelerate: Easing = CubicBezierEasing(0.05f, 0.7f, 0.1f, 1f),
    val emphasizedAccelerate: Easing = CubicBezierEasing(0.3f, 0f, 0.8f, 0.15f),
    /** When true, callers should snap to the end state (no animation). */
    val reduced: Boolean = false,
    /** List-item enter offset used by [com.threadline.core.designsystem.components] staggered rows. */
    val enterOffset: Dp = 12.dp,
) {
    /** Duration respecting the reduced-motion preference. */
    fun duration(ms: Int): Int = if (reduced) 0 else ms
}

val LocalMotion = staticCompositionLocalOf { MotionTokens() }

/**
 * Reads the system animator duration scale. 0f means the user turned animations off,
 * which Android exposes through `Settings.Global.ANIMATOR_DURATION_SCALE`.
 */
@Composable
fun rememberReducedMotion(): Boolean {
    val context = LocalContext.current
    return remember(context) {
        Settings.Global.getFloat(
            context.contentResolver,
            Settings.Global.ANIMATOR_DURATION_SCALE,
            1f,
        ) == 0f
    }
}
