// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.designsystem.theme

import androidx.compose.runtime.Immutable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/**
 * 8dp-based spacing scale. Screens must compose padding from these tokens so that
 * density changes (compact vs. comfortable) are a one-line override at the theme root.
 */
@Immutable
data class Spacing(
    val none: Dp = 0.dp,
    val xxs: Dp = 2.dp,
    val xs: Dp = 4.dp,
    val sm: Dp = 8.dp,
    val md: Dp = 12.dp,
    val lg: Dp = 16.dp,
    val xl: Dp = 24.dp,
    val xxl: Dp = 32.dp,
    val huge: Dp = 48.dp,
) {
    /** Standard screen gutter: 16dp on phones, 24dp on tablets. */
    fun gutter(compact: Boolean): Dp = if (compact) lg else xl
}

val LocalSpacing = staticCompositionLocalOf { Spacing() }
