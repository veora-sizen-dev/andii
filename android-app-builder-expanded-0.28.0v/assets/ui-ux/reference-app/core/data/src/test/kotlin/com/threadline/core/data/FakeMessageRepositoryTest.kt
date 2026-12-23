// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.data

import com.google.common.truth.Truth.assertThat
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.runTest
import org.junit.Test

class FakeMessageRepositoryTest {

    private val fixedNow = 1_767_225_600_000L
    private fun repository() = FakeMessageRepository(now = { fixedNow }, latencyMillis = 0)

    @Test
    fun `seed data is ordered newest first and stable`() = runTest {
        val messages = repository().observeMessages().first()
        assertThat(messages).hasSize(6)
        assertThat(messages.first().sender).isEqualTo("Maya Chen")
        assertThat(messages.first().receivedAtMillis).isEqualTo(fixedNow - 4 * 60_000)
        assertThat(messages.count { it.unread }).isEqualTo(2)
        assertThat(messages.count { it.starred }).isEqualTo(2)
    }

    @Test
    fun `refresh succeeds without mutating local data`() = runTest {
        val repo = repository()
        val before = repo.observeMessages().first()
        val result = repo.refresh()
        assertThat(result.isSuccess).isTrue()
        assertThat(repo.observeMessages().first()).isEqualTo(before)
    }

    @Test
    fun `refresh fails while failures remain and recovers afterwards`() = runTest {
        val repo = repository()
        repo.failuresRemaining.set(1)
        assertThat(repo.refresh().exceptionOrNull()).hasMessageThat().isEqualTo("No connection")
        assertThat(repo.refresh().isSuccess).isTrue()
    }

    @Test
    fun `setStarred toggles only the target message`() = runTest {
        val repo = repository()
        repo.setStarred("1", true)
        val messages = repo.observeMessages().first()
        assertThat(messages.first { it.id == "1" }.starred).isTrue()
        assertThat(messages.count { it.starred }).isEqualTo(3)
    }

    @Test
    fun `markRead clears the unread flag`() = runTest {
        val repo = repository()
        repo.markRead("1")
        assertThat(repo.observeMessages().first().first { it.id == "1" }.unread).isFalse()
    }
}
