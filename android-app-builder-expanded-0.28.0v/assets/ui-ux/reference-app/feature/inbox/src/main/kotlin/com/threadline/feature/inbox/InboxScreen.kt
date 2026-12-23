// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Email
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Star
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import com.threadline.core.designsystem.components.Avatar
import com.threadline.core.designsystem.components.ContentText
import com.threadline.core.designsystem.components.EmptyState
import com.threadline.core.designsystem.components.ErrorState
import com.threadline.core.designsystem.components.LoadingState
import com.threadline.core.designsystem.components.Tag
import com.threadline.core.designsystem.theme.ThreadlineTheme
import com.threadline.core.model.Message
import com.threadline.core.ui.AdaptiveTwoPane
import com.threadline.core.ui.ContentType
import com.threadline.core.ui.asHeading
import com.threadline.core.ui.decorative
import com.threadline.core.ui.rememberRelativeTime

/**
 * Stateless inbox screen. Every piece of data comes from [state]; every interaction leaves
 * through [onAction]. This is what makes the screen testable and previewable without a
 * ViewModel, repository or Hilt graph.
 *
 * Adaptive behaviour:
 * - Compact: list OR detail (detail replaces the list; system back clears the selection).
 * - Medium/Expanded: list and detail side by side via [AdaptiveTwoPane].
 */
@Composable
fun InboxScreen(
    state: InboxUiState,
    filter: InboxFilter,
    contentType: ContentType,
    onAction: (InboxAction) -> Unit,
    modifier: Modifier = Modifier,
    nowMillis: Long = System.currentTimeMillis(),
) {
    BackHandler(enabled = !contentType.isTwoPane && state.selectedId != null) {
        onAction(InboxAction.ClearSelection)
    }
    val selected = state.selectedMessage
    if (contentType.isTwoPane) {
        AdaptiveTwoPane(
            contentType = contentType,
            list = { InboxListPane(state, filter, onAction, nowMillis, Modifier.fillMaxSize()) },
            detail = {
                if (selected == null) {
                    NoMessageSelected(Modifier.fillMaxSize())
                } else {
                    MessageDetailPane(selected, onAction, nowMillis, Modifier.fillMaxSize())
                }
            },
            modifier = modifier,
        )
    } else if (selected == null) {
        InboxListPane(state, filter, onAction, nowMillis, modifier.fillMaxSize())
    } else {
        MessageDetailPane(
            message = selected,
            onAction = onAction,
            nowMillis = nowMillis,
            modifier = modifier.fillMaxSize(),
            showBack = true,
        )
    }
}

@Composable
private fun InboxListPane(
    state: InboxUiState,
    filter: InboxFilter,
    onAction: (InboxAction) -> Unit,
    nowMillis: Long,
    modifier: Modifier = Modifier,
) {
    Column(modifier) {
        TopAppBar(
            title = {
                Column {
                    Text(
                        text = stringResource(
                            if (filter == InboxFilter.All) R.string.inbox_title else R.string.inbox_starred_title,
                        ),
                        modifier = Modifier.asHeading(),
                    )
                    if (state.unreadCount > 0) {
                        Text(
                            text = pluralStringResource(
                                R.plurals.inbox_unread_count,
                                state.unreadCount,
                                state.unreadCount,
                            ),
                            style = MaterialTheme.typography.labelSmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                        )
                    }
                }
            },
            actions = {
                IconButton(onClick = { onAction(InboxAction.Refresh) }, enabled = !state.isRefreshing) {
                    if (state.isRefreshing) {
                        CircularProgressIndicator(modifier = Modifier.size(24.dp), strokeWidth = 2.dp)
                    } else {
                        Icon(
                            imageVector = Icons.Filled.Refresh,
                            contentDescription = stringResource(R.string.inbox_refresh),
                        )
                    }
                }
            },
        )
        val emptyAction: (() -> Unit)? = if (filter == InboxFilter.All) {
            { onAction(InboxAction.Refresh) }
        } else {
            null
        }
        when {
            state.isLoading -> LoadingState(message = stringResource(R.string.inbox_loading))

            state.errorRes != null -> ErrorState(
                title = stringResource(R.string.inbox_error_title),
                body = stringResource(state.errorRes),
                retryLabel = stringResource(R.string.inbox_retry),
                onRetry = { onAction(InboxAction.Retry) },
            )

            state.isEmpty -> EmptyState(
                title = stringResource(
                    if (filter == InboxFilter.All) R.string.inbox_empty_title else R.string.inbox_empty_starred_title,
                ),
                body = stringResource(
                    if (filter == InboxFilter.All) R.string.inbox_empty_body else R.string.inbox_empty_starred_body,
                ),
                icon = Icons.Filled.Email,
                actionLabel = emptyAction?.let { stringResource(R.string.inbox_refresh) },
                onAction = emptyAction,
            )

            else -> LazyColumn(
                modifier = Modifier.fillMaxSize(),
                contentPadding = PaddingValues(vertical = 8.dp),
            ) {
                items(state.messages, key = { it.id }) { message ->
                    MessageRow(
                        message = message,
                        selected = message.id == state.selectedId,
                        nowMillis = nowMillis,
                        onClick = { onAction(InboxAction.Select(message.id)) },
                        onToggleStar = { onAction(InboxAction.ToggleStar(message.id)) },
                    )
                    HorizontalDivider(modifier = Modifier.padding(start = 72.dp))
                }
            }
        }
    }
}

@Composable
private fun MessageRow(
    message: Message,
    selected: Boolean,
    nowMillis: Long,
    onClick: () -> Unit,
    onToggleStar: () -> Unit,
) {
    val unreadLabel = stringResource(R.string.inbox_unread)
    Surface(
        onClick = onClick,
        modifier = Modifier
            .fillMaxWidth()
            .semantics(mergeDescendants = true) {
                if (message.unread) stateDescription = unreadLabel
            },
        color = if (selected) {
            MaterialTheme.colorScheme.secondaryContainer
        } else {
            MaterialTheme.colorScheme.surface
        },
    ) {
        Row(
            modifier = Modifier.padding(horizontal = 16.dp, vertical = 12.dp),
            verticalAlignment = Alignment.Top,
        ) {
            Box {
                Avatar(name = message.sender, size = 40.dp)
                if (message.unread) {
                    // Decorative: the row's stateDescription already announces "Unread".
                    Box(
                        modifier = Modifier
                            .align(Alignment.TopEnd)
                            .size(10.dp)
                            .background(MaterialTheme.colorScheme.primary, CircleShape)
                            .decorative(),
                    )
                }
            }
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    ContentText(
                        text = message.sender,
                        style = MaterialTheme.typography.titleSmall,
                        fontWeight = if (message.unread) FontWeight.Bold else FontWeight.Normal,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                        modifier = Modifier.weight(1f),
                    )
                    Text(
                        text = rememberRelativeTime(message.receivedAtMillis, nowMillis),
                        style = MaterialTheme.typography.labelSmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
                ContentText(
                    text = message.subject,
                    style = MaterialTheme.typography.bodyMedium,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
                ContentText(
                    text = message.preview,
                    style = MaterialTheme.typography.bodySmall,
                    maxLines = 2,
                    overflow = TextOverflow.Ellipsis,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
                if (message.labels.isNotEmpty()) {
                    Row(
                        modifier = Modifier.padding(top = 4.dp),
                        horizontalArrangement = Arrangement.spacedBy(4.dp),
                    ) {
                        message.labels.take(2).forEach { label -> Tag(text = label) }
                    }
                }
            }
            IconButton(onClick = onToggleStar) {
                Icon(
                    imageVector = Icons.Filled.Star,
                    contentDescription = stringResource(
                        if (message.starred) R.string.inbox_unstar else R.string.inbox_star,
                    ),
                    tint = if (message.starred) {
                        MaterialTheme.colorScheme.primary
                    } else {
                        MaterialTheme.colorScheme.onSurfaceVariant
                    },
                )
            }
        }
    }
}

@Composable
private fun MessageDetailPane(
    message: Message,
    onAction: (InboxAction) -> Unit,
    nowMillis: Long,
    modifier: Modifier = Modifier,
    showBack: Boolean = false,
) {
    Column(modifier) {
        TopAppBar(
            navigationIcon = {
                if (showBack) {
                    IconButton(onClick = { onAction(InboxAction.ClearSelection) }) {
                        Icon(
                            imageVector = Icons.AutoMirrored.Filled.ArrowBack,
                            contentDescription = stringResource(R.string.inbox_back),
                        )
                    }
                }
            },
            title = {
                ContentText(
                    text = message.subject,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
            },
            actions = {
                IconButton(onClick = { onAction(InboxAction.ToggleStar(message.id)) }) {
                    Icon(
                        imageVector = Icons.Filled.Star,
                        contentDescription = stringResource(
                            if (message.starred) R.string.inbox_unstar else R.string.inbox_star,
                        ),
                        tint = if (message.starred) {
                            MaterialTheme.colorScheme.primary
                        } else {
                            MaterialTheme.colorScheme.onSurfaceVariant
                        },
                    )
                }
            },
        )
        Column(
            modifier = Modifier
                .fillMaxSize()
                .verticalScroll(rememberScrollState())
                .padding(horizontal = 24.dp, vertical = 16.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Avatar(
                    name = message.sender,
                    size = 48.dp,
                    contentDescription = stringResource(R.string.inbox_from, message.sender),
                )
                Spacer(Modifier.width(12.dp))
                Column {
                    ContentText(text = message.sender, style = MaterialTheme.typography.titleMedium)
                    Text(
                        text = rememberRelativeTime(message.receivedAtMillis, nowMillis),
                        style = MaterialTheme.typography.labelSmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
            }
            Spacer(Modifier.height(16.dp))
            ContentText(
                text = message.subject,
                style = MaterialTheme.typography.headlineSmall,
                modifier = Modifier.asHeading(),
            )
            if (message.labels.isNotEmpty()) {
                val labelsText = stringResource(R.string.inbox_labels, message.labels.joinToString())
                Row(
                    modifier = Modifier
                        .padding(top = 8.dp)
                        .clearAndSetSemantics { contentDescription = labelsText },
                    horizontalArrangement = Arrangement.spacedBy(4.dp),
                ) {
                    message.labels.forEach { label -> Tag(text = label) }
                }
            }
            Spacer(Modifier.height(12.dp))
            HorizontalDivider()
            Spacer(Modifier.height(12.dp))
            ContentText(text = message.body, style = MaterialTheme.typography.bodyLarge)
        }
    }
}

@Composable
private fun NoMessageSelected(modifier: Modifier = Modifier) {
    EmptyState(
        title = stringResource(R.string.inbox_select_message),
        body = stringResource(R.string.inbox_select_message_body),
        modifier = modifier,
        icon = Icons.Filled.Email,
    )
}

@Preview(name = "Phone", device = "spec:width=411dp,height=891dp,dpi=420", showBackground = true)
@Composable
private fun InboxCompactPreview() {
    ThreadlineTheme {
        InboxScreen(
            state = previewState(),
            filter = InboxFilter.All,
            contentType = ContentType.Compact,
            onAction = {},
            nowMillis = PreviewNow,
        )
    }
}

@Preview(name = "Tablet", device = "spec:width=1280dp,height=800dp,dpi=240", showBackground = true)
@Composable
private fun InboxExpandedPreview() {
    ThreadlineTheme {
        InboxScreen(
            state = previewState(selectedId = "1"),
            filter = InboxFilter.All,
            contentType = ContentType.Expanded,
            onAction = {},
            nowMillis = PreviewNow,
        )
    }
}
