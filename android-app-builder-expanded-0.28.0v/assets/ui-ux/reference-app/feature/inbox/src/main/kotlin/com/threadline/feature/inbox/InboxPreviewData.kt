// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import com.threadline.core.model.Message

/**
 * Frozen "now" for previews and screenshot tests (2026-01-01T00:00:00Z).
 * Freezing time is what makes relative timestamps ("4 min. ago") deterministic in baselines.
 */
internal const val PreviewNow: Long = 1_767_225_600_000L

internal fun previewState(selectedId: String? = null): InboxUiState {
    val minute = 60_000L
    val messages = listOf(
        Message(
            id = "1",
            sender = "Maya Chen",
            subject = "Threadline v1 design review",
            preview = "The adaptive layout spec is ready. Can you review the tablet breakpoints?",
            body = "The adaptive layout spec is ready. The list-detail pattern uses 600dp and 840dp breakpoints.",
            labels = listOf("Design", "Urgent"),
            receivedAtMillis = PreviewNow - 4 * minute,
            unread = true,
        ),
        Message(
            id = "2",
            sender = "Tomás Rivera",
            subject = "Compose compiler metrics",
            preview = "Recomposition counts dropped by 38% after the state hoisting pass.",
            body = "Recomposition counts dropped by 38% after the state hoisting pass.",
            labels = listOf("Engineering"),
            receivedAtMillis = PreviewNow - 26 * minute,
            unread = true,
        ),
        Message(
            id = "3",
            sender = "Priya Nair",
            subject = "Accessibility audit",
            preview = "TalkBack announces unread state and the star action.",
            body = "TalkBack announces unread state and the star action.",
            labels = listOf("Accessibility"),
            receivedAtMillis = PreviewNow - 70 * minute,
            starred = true,
        ),
    )
    return InboxUiState(
        isLoading = false,
        messages = messages,
        selectedId = selectedId,
    )
}
