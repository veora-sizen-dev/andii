// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.ui

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.material3.VerticalDivider
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

/**
 * List-detail container without a third-party dependency.
 *
 * - [ContentType.Compact]: only [list] is shown; navigation to the detail is a full-screen push.
 * - [ContentType.Medium]: list pane is capped at 320dp, detail takes the rest.
 * - [ContentType.Expanded]: list pane is [expandedListWidth] (default 360dp), detail takes the rest.
 *
 * The layout uses [BoxWithConstraints] so the *actual* pane width – not the window width – drives
 * the list cap; inside a multi-window split the window can be narrower than the class suggests.
 */
@Composable
fun AdaptiveTwoPane(
    contentType: ContentType,
    list: @Composable () -> Unit,
    detail: @Composable () -> Unit,
    modifier: Modifier = Modifier,
    expandedListWidth: Dp = 360.dp,
) {
    if (!contentType.isTwoPane) {
        Box(modifier.fillMaxSize()) { list() }
        return
    }
    BoxWithConstraints(modifier.fillMaxSize()) {
        val listWidth = when (contentType) {
            ContentType.Compact -> maxWidth
            ContentType.Medium -> minOf(320.dp, maxWidth * 0.45f)
            else -> minOf(expandedListWidth, maxWidth * 0.4f)
        }
        Row(Modifier.fillMaxSize()) {
            Box(Modifier.width(listWidth).fillMaxHeight()) { list() }
            VerticalDivider()
            Box(
                Modifier
                    .weight(1f)
                    .widthIn(min = 320.dp)
                    .fillMaxHeight(),
            ) {
                detail()
            }
        }
    }
}
