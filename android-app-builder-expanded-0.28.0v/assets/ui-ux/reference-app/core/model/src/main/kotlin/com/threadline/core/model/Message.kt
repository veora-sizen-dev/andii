// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.model

import androidx.compose.runtime.Immutable

/**
 * A single inbox message. Immutable, framework-free and UI-agnostic so it can be produced by
 * any data source (network, Room, fake) and rendered by any feature.
 *
 * Time is stored as epoch millis rather than a formatted string: formatting is a UI concern
 * that depends on locale and on "now", both of which belong to the presentation layer.
 */
@Immutable
data class Message(
    val id: String,
    val sender: String,
    val subject: String,
    val preview: String,
    val body: String,
    val labels: List<String> = emptyList(),
    val receivedAtMillis: Long,
    val unread: Boolean = false,
    val starred: Boolean = false,
) {
    /** First character used for the avatar fallback, or '?' for blank senders. */
    val initial: String
        get() = sender.trim().firstOrNull()?.uppercase() ?: "?"
}
