// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.ui

import androidx.compose.runtime.Composable
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/**
 * App-level window size class, aligned with the Material 3 breakpoints (600dp / 840dp).
 *
 * Computed once at the app root and passed down explicitly instead of being re-read inside
 * every composable: this keeps previews and tests able to render any size by passing a value.
 */
enum class ContentType {
    /** Phones in portrait: one pane at a time. */
    Compact,

    /** Large phones, small tablets, split-screen: list + detail side by side. */
    Medium,

    /** Tablets, foldables unfolded, desktop: list + detail with wider gutters. */
    Expanded;

    val isTwoPane: Boolean get() = this != Compact

    companion object {
        /** Pure mapping used by unit tests and by [rememberContentType]. */
        fun fromWidth(width: Dp): ContentType = when {
            width < 600.dp -> Compact
            width < 840.dp -> Medium
            else -> Expanded
        }
    }
}

/** Window size class of the current app window (configuration is updated on resize). */
@Composable
@ReadOnlyComposable
fun rememberContentType(): ContentType =
    ContentType.fromWidth(LocalConfiguration.current.screenWidthDp.dp)
