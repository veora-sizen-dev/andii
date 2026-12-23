// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.threadline.core.data.MessageRepository
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.receiveAsFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock

/**
 * MVI ViewModel for the inbox.
 *
 * - State: one [StateFlow]<[InboxUiState]>, produced by combining the repository flow with
 *   local UI fields. The screen never mutates state itself.
 * - Actions: [onAction] is the only entry point; it is safe to call from tests.
 * - Effects: a buffered [Channel] converted to a Flow, so snackbars are consumed exactly once.
 *
 * [selectedId] is persisted in [SavedStateHandle], which survives process death (Navigation 3
 * scopes a SavedStateHandle to each entry). [filter] comes from the navigation key.
 */
class InboxViewModel(
    private val repository: MessageRepository,
    private val savedStateHandle: SavedStateHandle,
    private val filter: InboxFilter,
) : ViewModel() {

    private val _uiState = MutableStateFlow(
        InboxUiState(selectedId = savedStateHandle[KEY_SELECTED_ID]),
    )
    val uiState: StateFlow<InboxUiState> = _uiState.asStateFlow()

    private val _effects = Channel<InboxEffect>(Channel.BUFFERED)
    val effects: Flow<InboxEffect> = _effects.receiveAsFlow()

    private val refreshMutex = Mutex()

    init {
        viewModelScope.launch {
            repository.observeMessages().collect { all ->
                val visible = when (filter) {
                    InboxFilter.All -> all
                    InboxFilter.Starred -> all.filter { it.starred }
                }
                _uiState.update { state ->
                    // Drop a selection that no longer exists in this filter (e.g. after unstar).
                    val selection = state.selectedId?.takeIf { id -> visible.any { it.id == id } }
                    state.copy(messages = visible, selectedId = selection, isLoading = false)
                }
            }
        }
        refresh()
    }

    fun onAction(action: InboxAction) {
        when (action) {
            InboxAction.Refresh, InboxAction.Retry -> refresh()
            is InboxAction.Select -> select(action.id)
            InboxAction.ClearSelection -> select(null)
            is InboxAction.ToggleStar -> toggleStar(action.id)
        }
    }

    private fun select(id: String?) {
        savedStateHandle[KEY_SELECTED_ID] = id
        _uiState.update { it.copy(selectedId = id) }
        val message = _uiState.value.messages.firstOrNull { it.id == id } ?: return
        if (message.unread) {
            viewModelScope.launch { repository.markRead(message.id) }
        }
    }

    private fun toggleStar(id: String) {
        val message = _uiState.value.messages.firstOrNull { it.id == id } ?: return
        viewModelScope.launch {
            repository.setStarred(id, !message.starred)
                .onFailure { _effects.send(InboxEffect.ShowSnackbar(R.string.inbox_action_failed)) }
        }
    }

    private fun refresh() {
        viewModelScope.launch {
            // Coalesce repeated taps (e.g. double-click on the refresh icon).
            if (!refreshMutex.tryLock()) return@launch
            try {
                _uiState.update { it.copy(isRefreshing = true, errorRes = null) }
                val result = repository.refresh()
                _uiState.update { state ->
                    val failed = result.isFailure
                    state.copy(
                        isRefreshing = false,
                        isLoading = false,
                        errorRes = if (failed && state.messages.isEmpty()) {
                            R.string.inbox_error_body
                        } else {
                            null
                        },
                    )
                }
                if (result.isFailure) {
                    _effects.send(InboxEffect.ShowSnackbar(R.string.inbox_action_failed))
                }
            } finally {
                refreshMutex.unlock()
            }
        }
    }

    private companion object {
        const val KEY_SELECTED_ID = "selectedId"
    }
}
