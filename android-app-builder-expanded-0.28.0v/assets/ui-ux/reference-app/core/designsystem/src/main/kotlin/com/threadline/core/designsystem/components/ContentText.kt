// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.designsystem.components

import androidx.compose.foundation.text.BasicText
import androidx.compose.material3.LocalTextStyle
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.tooling.preview.Preview
import com.threadline.core.designsystem.theme.ThreadlineTheme

/**
 * Text for user-generated content (names, subjects, bodies).
 *
 * Why not Material `Text`: it always inherits the paragraph direction from the layout, so an
 * English sentence inside an Arabic (RTL) screen gets its trailing punctuation moved to the
 * left edge ("?review the breakpoints") by the Unicode bidi algorithm. [TextDirection.Content]
 * lets each string pick its own direction from its first strong character, which is the
 * recommended behaviour for mixed-direction content.
 */
@Composable
fun ContentText(
    text: String,
    modifier: Modifier = Modifier,
    style: TextStyle = LocalTextStyle.current,
    color: Color = Color.Unspecified,
    fontWeight: FontWeight? = null,
    maxLines: Int = Int.MAX_VALUE,
    overflow: TextOverflow = TextOverflow.Clip,
) {
    BasicText(
        text = text,
        modifier = modifier,
        style = style.copy(
            color = if (color == Color.Unspecified) style.color else color,
            fontWeight = fontWeight ?: style.fontWeight,
            textDirection = TextDirection.Content,
        ),
        maxLines = maxLines,
        overflow = overflow,
    )
}

@Preview
@Composable
private fun ContentTextPreview() {
    ThreadlineTheme { ContentText("Maya Chen") }
}
