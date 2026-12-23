// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.data

import com.threadline.core.model.Message
import kotlinx.coroutines.flow.Flow

/**
 * Read/write contract for inbox data.
 *
 * Reads are exposed as a cold [Flow] (StateFlow in the fake) so the ViewModel can combine
 * them with its own UI state; writes are `suspend` and return [Result] so failures can be
 * surfaced as one-shot effects instead of crashing.
 */
interface MessageRepository {
    fun observeMessages(): Flow<List<Message>>

    suspend fun refresh(): Result<Unit>

    suspend fun setStarred(id: String, starred: Boolean): Result<Unit>

    suspend fun markRead(id: String): Result<Unit>
}
