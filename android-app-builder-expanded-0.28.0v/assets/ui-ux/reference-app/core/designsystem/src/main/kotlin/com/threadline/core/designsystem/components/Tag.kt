// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.designsystem.components

import androidx.compose.foundation.layout.padding
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import com.threadline.core.designsystem.theme.ThreadlineTheme

/**
 * Compact, non-interactive label for categories/status.
 *
 * Accessibility notes:
 * - It is plain text, so TalkBack reads it as part of the row; never add a redundant
 *   contentDescription (Accessibility Test Framework `RedundantDescriptionCheck`).
 * - The 2dp/8dp padding keeps the tag's visual bounds tight; interactive tags must use a
 *   `FilterChip`/`AssistChip` instead so the 48dp touch target is provided by Material.
 */
@Composable
fun Tag(
    text: String,
    modifier: Modifier = Modifier,
    containerColor: Color = MaterialTheme.colorScheme.secondaryContainer,
    contentColor: Color = MaterialTheme.colorScheme.onSecondaryContainer,
) {
    Surface(
        modifier = modifier,
        shape = MaterialTheme.shapes.small,
        color = containerColor,
        contentColor = contentColor,
    ) {
        Text(
            text = text,
            modifier = Modifier.padding(horizontal = 8.dp, vertical = 2.dp),
            style = MaterialTheme.typography.labelSmall,
        )
    }
}

@Preview
@Composable
private fun TagPreview() {
    ThreadlineTheme {
        Tag(text = "Design")
    }
}
