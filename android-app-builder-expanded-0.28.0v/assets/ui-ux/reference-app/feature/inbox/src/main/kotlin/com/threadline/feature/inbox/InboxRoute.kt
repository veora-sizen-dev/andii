// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalResources
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.createSavedStateHandle
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import com.threadline.core.data.MessageRepository
import com.threadline.core.ui.ContentType

/**
 * Stateful wrapper: creates the ViewModel scoped to the current Navigation 3 entry,
 * collects state lifecycle-aware, and turns one-shot effects into snackbars.
 *
 * The repository is passed in (not looked up from a DI container) so the same route can be
 * previewed/tested with a fake. In a Hilt app the factory would be replaced by @HiltViewModel.
 */
@Composable
fun InboxRoute(
    filter: InboxFilter,
    contentType: ContentType,
    repository: MessageRepository,
    modifier: Modifier = Modifier,
    nowMillis: Long = System.currentTimeMillis(),
) {
    val viewModel: InboxViewModel = viewModel(
        factory = viewModelFactory {
            initializer { InboxViewModel(repository, createSavedStateHandle(), filter) }
        },
    )
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    val snackbarHostState = remember { SnackbarHostState() }
    val resources = LocalResources.current
    LaunchedEffect(viewModel) {
        viewModel.effects.collect { effect ->
            when (effect) {
                is InboxEffect.ShowSnackbar ->
                    snackbarHostState.showSnackbar(resources.getString(effect.messageRes))
            }
        }
    }
    Box(modifier.fillMaxSize()) {
        InboxScreen(
            state = state,
            filter = filter,
            contentType = contentType,
            onAction = viewModel::onAction,
            nowMillis = nowMillis,
        )
        SnackbarHost(
            hostState = snackbarHostState,
            modifier = Modifier.align(Alignment.BottomCenter),
        )
    }
}
