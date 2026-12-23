// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.ui

import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription

/**
 * Small, named semantics helpers so screens read like design annotations.
 * Keeping them here (instead of repeating `semantics { ... }` lambdas) makes accessibility
 * code reviewable and greppable: `rg "asHeading|decorative|state"`.
 */

/** Marks a text node as a heading for TalkBack's heading navigation. */
fun Modifier.asHeading(): Modifier = semantics { heading() }

/** Removes a decorative node (icon, avatar, divider) from the accessibility tree. */
fun Modifier.decorative(): Modifier = clearAndSetSemantics { }

/** Exposes a dynamic state ("Unread", "Selected") without changing the visible label. */
fun Modifier.stateDescription(text: String): Modifier = semantics { stateDescription = text }
