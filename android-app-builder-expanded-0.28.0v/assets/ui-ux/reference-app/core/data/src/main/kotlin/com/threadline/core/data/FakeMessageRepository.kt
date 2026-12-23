// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.data

import com.threadline.core.model.Message
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import java.io.IOException
import java.util.concurrent.atomic.AtomicInteger

/**
 * In-memory repository used by the reference app and its tests.
 *
 * [now] is injected so tests (and screenshot baselines) get stable timestamps; [latencyMillis]
 * and [failuresRemaining] make loading/error states reproducible without a network stack.
 */
class FakeMessageRepository(
    private val now: () -> Long = System::currentTimeMillis,
    private val latencyMillis: Long = 250,
    initialMessages: List<Message>? = null,
) : MessageRepository {

    /** Number of upcoming [refresh] calls that fail with an [IOException]. */
    val failuresRemaining = AtomicInteger(0)

    // null means "use the sample inbox"; pass emptyList() to exercise the empty/error states.
    private val messages = MutableStateFlow(initialMessages ?: seed(now()))

    override fun observeMessages(): Flow<List<Message>> = messages.asStateFlow()

    override suspend fun refresh(): Result<Unit> {
        delay(latencyMillis)
        if (failuresRemaining.getAndUpdate { if (it > 0) it - 1 else 0 } > 0) {
            return Result.failure(IOException("No connection"))
        }
        // A real implementation would merge the server response into the local cache; the
        // fake only simulates latency and failure so tests can drive loading/error states.
        return Result.success(Unit)
    }

    override suspend fun setStarred(id: String, starred: Boolean): Result<Unit> {
        messages.update { list -> list.map { if (it.id == id) it.copy(starred = starred) else it } }
        return Result.success(Unit)
    }

    override suspend fun markRead(id: String): Result<Unit> {
        messages.update { list -> list.map { if (it.id == id) it.copy(unread = false) else it } }
        return Result.success(Unit)
    }

    private fun seed(now: Long): List<Message> {
        val minute = 60_000L
        return listOf(
            Message(
                id = "1",
                sender = "Maya Chen",
                subject = "Threadline v1 design review",
                preview = "The adaptive layout spec is ready. Can you review the tablet breakpoints before Thursday?",
                body = "Hi Fareed,\n\nThe adaptive layout spec is ready. The list-detail pattern now uses " +
                    "600dp for the medium breakpoint and 840dp for expanded, matching the Material 3 " +
                    "window size classes. Could you review the tablet breakpoints before Thursday?\n\nThanks,\nMaya",
                labels = listOf("Design", "Urgent"),
                receivedAtMillis = now - 4 * minute,
                unread = true,
            ),
            Message(
                id = "2",
                sender = "Tomás Rivera",
                subject = "Compose compiler metrics for the inbox",
                preview = "Strong skipping is on and recomposition counts dropped by 38% after the state hoisting pass.",
                body = "Fareed,\n\nStrong skipping is on and recomposition counts dropped by 38% after the " +
                    "state hoisting pass. The only remaining hotspot is the avatar row, which we should " +
                    "wrap in a keyed item.\n\nTomás",
                labels = listOf("Engineering", "Performance"),
                receivedAtMillis = now - 26 * minute,
                unread = true,
            ),
            Message(
                id = "3",
                sender = "Priya Nair",
                subject = "Accessibility audit: inbox list",
                preview = "TalkBack now announces unread state and the star action. Two touch targets are still 44dp.",
                body = "The TalkBack pass is done. Unread state is announced through stateDescription and the " +
                    "star action is exposed as a custom action. Two icon buttons in the toolbar still " +
                    "measure 44dp; they need minimumInteractiveComponentSize.\n\nPriya",
                labels = listOf("Accessibility"),
                receivedAtMillis = now - 70 * minute,
                starred = true,
            ),
            Message(
                id = "4",
                sender = "Lucas Meyer",
                subject = "Arabic and Hebrew string review",
                preview = "RTL screenshots look correct with start/end padding. Please confirm the date format.",
                body = "The RTL screenshots look correct now that every horizontal padding uses start/end " +
                    "instead of left/right. Please confirm the date format for the Arabic build; I used " +
                    "the locale default.\n\nLucas",
                labels = listOf("Localization"),
                receivedAtMillis = now - 3 * 60 * minute,
            ),
            Message(
                id = "5",
                sender = "Amina Haddad",
                subject = "Dynamic color contrast report",
                preview = "All 96 role pairs pass WCAG AA at the current seed. The tonal spot scheme is the safest default.",
                body = "All 96 foreground/background role pairs pass WCAG AA at the current seed (#00696D). " +
                    "The tonal spot scheme is the safest default for brand consistency; vibrant pushes two " +
                    "container pairs to 3.1:1, so keep it opt-in.\n\nAmina",
                labels = listOf("Design", "Theming"),
                receivedAtMillis = now - 26 * 60 * minute,
            ),
            Message(
                id = "6",
                sender = "Noah Kim",
                subject = "Release checklist for 1.4",
                preview = "Lint is clean, screenshot tests are recorded on phone and tablet, and the APK is signed.",
                body = "Release checklist for 1.4 is green: lint clean, screenshot tests recorded on phone, " +
                    "foldable and tablet, accessibility checks at Error level, and the APK is signed with the " +
                    "upload key.\n\nNoah",
                labels = listOf("Release"),
                receivedAtMillis = now - 50 * 60 * minute,
                starred = true,
            ),
        )
    }
}
