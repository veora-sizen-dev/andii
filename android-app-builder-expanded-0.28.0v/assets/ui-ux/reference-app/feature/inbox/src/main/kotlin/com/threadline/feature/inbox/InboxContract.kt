// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.annotation.StringRes
import androidx.compose.runtime.Immutable
import com.threadline.core.model.Message
import kotlinx.serialization.Serializable

/** Which slice of the inbox a destination shows. Part of the navigation key. */
@Serializable
enum class InboxFilter { All, Starred }

/**
 * Single immutable UI state (MVI). Every field is derived from the repository flow or from a
 * user action, so the screen can be rendered as a pure function of this value.
 */
@Immutable
data class InboxUiState(
    val isLoading: Boolean = true,
    val isRefreshing: Boolean = false,
    val messages: List<Message> = emptyList(),
    val selectedId: String? = null,
    @param:StringRes val errorRes: Int? = null,
) {
    val isEmpty: Boolean get() = !isLoading && errorRes == null && messages.isEmpty()
    val hasContent: Boolean get() = !isLoading && errorRes == null && messages.isNotEmpty()
    val selectedMessage: Message? get() = messages.firstOrNull { it.id == selectedId }
    val unreadCount: Int get() = messages.count { it.unread }
}

/** Everything the user can do on this screen. */
sealed interface InboxAction {
    data object Refresh : InboxAction
    data object Retry : InboxAction
    data class Select(val id: String) : InboxAction
    data object ClearSelection : InboxAction
    data class ToggleStar(val id: String) : InboxAction
}

/** One-shot events (snackbars) that must not be replayed on configuration change. */
sealed interface InboxEffect {
    data class ShowSnackbar(@param:StringRes val messageRes: Int) : InboxEffect
}
