// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.app

import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Email
import androidx.compose.material.icons.filled.Star
import androidx.compose.material3.Icon
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationRail
import androidx.compose.material3.NavigationRailItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.lifecycle.viewmodel.navigation3.rememberViewModelStoreNavEntryDecorator
import androidx.navigation3.runtime.NavBackStack
import androidx.navigation3.runtime.NavKey
import androidx.navigation3.runtime.entryProvider
import androidx.navigation3.runtime.rememberNavBackStack
import androidx.navigation3.runtime.rememberSaveableStateHolderNavEntryDecorator
import androidx.navigation3.ui.NavDisplay
import com.threadline.core.data.MessageRepository
import com.threadline.core.ui.ContentType
import com.threadline.core.ui.rememberContentType
import com.threadline.feature.inbox.InboxFilter
import com.threadline.feature.inbox.InboxKey
import com.threadline.feature.inbox.InboxRoute

/**
 * App root: a Navigation 3 [NavDisplay] inside an adaptive navigation container.
 *
 * - Compact windows get a bottom [NavigationBar]; medium/expanded windows get a
 *   [NavigationRail] (same destinations, different placement – the Reply/Jetchat pattern).
 * - The back stack is a `rememberNavBackStack`, i.e. it survives configuration changes and
 *   process death because [InboxKey] is `@Serializable`.
 * - Entry decorators scope a ViewModelStore and a SaveableStateHolder to each entry, so the
 *   All and Starred tabs keep independent scroll/selection state.
 */
@Composable
fun ThreadlineApp(
    repository: MessageRepository,
    modifier: Modifier = Modifier,
    contentType: ContentType = rememberContentType(),
) {
    val backStack = rememberNavBackStack(InboxKey(InboxFilter.All))
    val current = backStack.lastOrNull() as? InboxKey ?: InboxKey(InboxFilter.All)
    val onNavigate: (InboxFilter) -> Unit = { filter -> backStack.navigateTo(InboxKey(filter)) }

    Scaffold(
        modifier = modifier,
        // The panes own their top insets (TopAppBar) and the nav components own the bottom
        // ones, so the Scaffold itself must not add system insets twice.
        contentWindowInsets = WindowInsets(0),
        bottomBar = {
            if (!contentType.isTwoPane) {
                ThreadlineNavigationBar(selected = current.filter, onNavigate = onNavigate)
            }
        },
    ) { innerPadding ->
        Row(
            Modifier
                .padding(innerPadding)
                .fillMaxSize(),
        ) {
            if (contentType.isTwoPane) {
                ThreadlineNavigationRail(selected = current.filter, onNavigate = onNavigate)
            }
            NavDisplay(
                backStack = backStack,
                modifier = Modifier.weight(1f),
                onBack = { backStack.removeLastOrNull() },
                entryDecorators = listOf(
                    rememberSaveableStateHolderNavEntryDecorator(),
                    rememberViewModelStoreNavEntryDecorator(),
                ),
                entryProvider = entryProvider {
                    entry<InboxKey> { key ->
                        InboxRoute(
                            filter = key.filter,
                            contentType = contentType,
                            repository = repository,
                        )
                    }
                },
            )
        }
    }
}

@Composable
private fun ThreadlineNavigationBar(
    selected: InboxFilter,
    onNavigate: (InboxFilter) -> Unit,
) {
    NavigationBar {
        InboxFilter.entries.forEach { filter ->
            NavigationBarItem(
                selected = selected == filter,
                onClick = { onNavigate(filter) },
                icon = { Icon(filter.icon(), contentDescription = null) },
                label = { Text(filter.label()) },
            )
        }
    }
}

@Composable
private fun ThreadlineNavigationRail(
    selected: InboxFilter,
    onNavigate: (InboxFilter) -> Unit,
) {
    NavigationRail {
        InboxFilter.entries.forEach { filter ->
            NavigationRailItem(
                selected = selected == filter,
                onClick = { onNavigate(filter) },
                icon = { Icon(filter.icon(), contentDescription = null) },
                label = { Text(filter.label()) },
            )
        }
    }
}

private fun InboxFilter.icon() = when (this) {
    InboxFilter.All -> Icons.Filled.Email
    InboxFilter.Starred -> Icons.Filled.Star
}

@Composable
private fun InboxFilter.label(): String = stringResource(
    when (this) {
        InboxFilter.All -> com.threadline.feature.inbox.R.string.inbox_nav_inbox
        InboxFilter.Starred -> com.threadline.feature.inbox.R.string.inbox_nav_starred
    },
)

/**
 * Top-level tab switch: drop every Inbox entry and add the new one, so the back stack never
 * grows when the user taps between tabs (same approach as Jetchat's `openConversation`).
 */
private fun NavBackStack<NavKey>.navigateTo(key: InboxKey) {
    removeAll { it is InboxKey }
    add(key)
}
