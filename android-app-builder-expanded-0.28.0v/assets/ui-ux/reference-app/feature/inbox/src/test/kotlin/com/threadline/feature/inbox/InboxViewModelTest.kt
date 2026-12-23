// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.lifecycle.SavedStateHandle
import app.cash.turbine.test
import com.google.common.truth.Truth.assertThat
import com.threadline.core.data.FakeMessageRepository
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.test.runTest
import org.junit.Rule
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class InboxViewModelTest {

    @get:Rule
    val mainDispatcherRule = MainDispatcherRule()

    private fun repository() = FakeMessageRepository(now = { PreviewNow }, latencyMillis = 0)

    private fun viewModel(
        repository: FakeMessageRepository = repository(),
        filter: InboxFilter = InboxFilter.All,
        savedState: SavedStateHandle = SavedStateHandle(),
    ) = InboxViewModel(repository, savedState, filter)

    @Test
    fun `initial load exposes content and clears the loading flag`() = runTest {
        val vm = viewModel()
        vm.uiState.test {
            val state = awaitItem()
            assertThat(state.isLoading).isFalse()
            assertThat(state.hasContent).isTrue()
            assertThat(state.messages).hasSize(6)
            assertThat(state.unreadCount).isEqualTo(2)
        }
    }

    @Test
    fun `selecting a message persists the id and marks the message read`() = runTest {
        val savedState = SavedStateHandle()
        val vm = viewModel(savedState = savedState)

        vm.onAction(InboxAction.Select("1"))

        assertThat(vm.uiState.value.selectedId).isEqualTo("1")
        assertThat(savedState.get<String>("selectedId")).isEqualTo("1")
        assertThat(vm.uiState.value.selectedMessage?.unread).isFalse()
        assertThat(vm.uiState.value.unreadCount).isEqualTo(1)
    }

    @Test
    fun `selection is restored from SavedStateHandle after process death`() = runTest {
        val vm = viewModel(savedState = SavedStateHandle(mapOf("selectedId" to "2")))
        assertThat(vm.uiState.value.selectedId).isEqualTo("2")
        assertThat(vm.uiState.value.selectedMessage?.sender).isEqualTo("Tomás Rivera")
    }

    @Test
    fun `clear selection removes it from state and saved state`() = runTest {
        val savedState = SavedStateHandle()
        val vm = viewModel(savedState = savedState)
        vm.onAction(InboxAction.Select("1"))

        vm.onAction(InboxAction.ClearSelection)

        assertThat(vm.uiState.value.selectedId).isNull()
        assertThat(savedState.get<String>("selectedId")).isNull()
    }

    @Test
    fun `starred filter only exposes starred messages`() = runTest {
        val vm = viewModel(filter = InboxFilter.Starred)
        assertThat(vm.uiState.value.messages.map { it.id }).containsExactly("3", "6")
    }

    @Test
    fun `unstarring the selected message drops it and the selection from the starred filter`() = runTest {
        val vm = viewModel(filter = InboxFilter.Starred)
        vm.onAction(InboxAction.Select("3"))

        vm.onAction(InboxAction.ToggleStar("3"))

        assertThat(vm.uiState.value.messages.map { it.id }).containsExactly("6")
        assertThat(vm.uiState.value.selectedId).isNull()
    }

    @Test
    fun `refresh failure with an empty inbox exposes the error state`() = runTest {
        val repo = FakeMessageRepository(
            now = { PreviewNow },
            latencyMillis = 0,
            initialMessages = emptyList(),
        )
        repo.failuresRemaining.set(1)
        val vm = viewModel(repository = repo)

        val state = vm.uiState.value
        assertThat(state.errorRes).isEqualTo(R.string.inbox_error_body)
        assertThat(state.isEmpty).isFalse()
        assertThat(state.hasContent).isFalse()
    }

    @Test
    fun `refresh failure with content keeps content and emits a snackbar effect`() = runTest {
        val repo = repository()
        repo.failuresRemaining.set(1)
        val vm = viewModel(repository = repo)

        vm.uiState.test {
            val state = awaitItem()
            assertThat(state.errorRes).isNull()
            assertThat(state.hasContent).isTrue()
        }
        vm.effects.test {
            assertThat(awaitItem()).isEqualTo(InboxEffect.ShowSnackbar(R.string.inbox_action_failed))
        }
    }

    @Test
    fun `successful refresh clears the error state and stops the refreshing indicator`() = runTest {
        val repo = repository()
        repo.failuresRemaining.set(1)
        val vm = viewModel(repository = repo)
        assertThat(vm.uiState.value.isRefreshing).isFalse()

        vm.onAction(InboxAction.Retry)

        assertThat(vm.uiState.value.errorRes).isNull()
        assertThat(vm.uiState.value.isRefreshing).isFalse()
        assertThat(vm.uiState.value.unreadCount).isEqualTo(2)
    }
}
