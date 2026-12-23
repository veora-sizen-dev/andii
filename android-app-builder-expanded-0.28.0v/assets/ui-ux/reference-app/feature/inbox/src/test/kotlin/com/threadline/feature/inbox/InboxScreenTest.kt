// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.compose.ui.test.DeviceConfigurationOverride
import androidx.compose.ui.test.FontScale
import androidx.compose.ui.test.LayoutDirection as LayoutDirectionOverride
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.assert
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.getUnclippedBoundsInRoot
import androidx.compose.ui.test.hasClickAction
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onAllNodesWithContentDescription
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.google.common.truth.Truth.assertThat
import com.google.common.truth.Truth.assertWithMessage
import com.threadline.core.designsystem.theme.ThreadlineTheme
import com.threadline.core.ui.ContentType
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Behaviour and semantics tests for the stateless screen. Robolectric runs them as JVM unit
 * tests, so they are fast enough for every PR and need no emulator.
 */
@RunWith(AndroidJUnit4::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class InboxScreenTest {

    @get:Rule
    val composeRule = createComposeRule()

    private fun setScreen(
        state: InboxUiState = previewState(),
        filter: InboxFilter = InboxFilter.All,
        contentType: ContentType = ContentType.Compact,
        onAction: (InboxAction) -> Unit = {},
    ) {
        composeRule.setContent {
            ThreadlineTheme(darkTheme = false, dynamicColor = false) {
                InboxScreen(
                    state = state,
                    filter = filter,
                    contentType = contentType,
                    onAction = onAction,
                    nowMillis = PreviewNow,
                )
            }
        }
    }

    @Test
    fun `content renders sender, subject and unread count`() {
        setScreen()
        composeRule.onNodeWithText("Maya Chen").assertIsDisplayed()
        composeRule.onNodeWithText("Threadline v1 design review").assertIsDisplayed()
        composeRule.onNodeWithText("2 unread").assertIsDisplayed()
    }

    @Test
    fun `tapping a row emits Select with the message id`() {
        val actions = mutableListOf<InboxAction>()
        setScreen(onAction = { actions += it })
        composeRule.onNodeWithText("Threadline v1 design review").performClick()
        assertThat(actions).containsExactly(InboxAction.Select("1"))
    }

    @Test
    fun `star button emits ToggleStar and is described for TalkBack`() {
        val actions = mutableListOf<InboxAction>()
        setScreen(onAction = { actions += it })
        composeRule.onAllNodesWithContentDescription("Star message")[0].performClick()
        assertThat(actions).containsExactly(InboxAction.ToggleStar("1"))
    }

    @Test
    fun `unread rows expose a state description`() {
        setScreen()
        composeRule.onNodeWithText("Maya Chen")
            .assert(SemanticsMatcher.expectValue(SemanticsProperties.StateDescription, "Unread"))
    }

    @Test
    fun `screen title is a heading`() {
        setScreen()
        composeRule.onNodeWithText("Inbox")
            .assert(SemanticsMatcher.keyIsDefined(SemanticsProperties.Heading))
    }

    @Test
    fun `loading state announces progress`() {
        setScreen(state = InboxUiState(isLoading = true))
        composeRule.onNodeWithText("Loading messages").assertIsDisplayed()
    }

    @Test
    fun `error state offers retry`() {
        val actions = mutableListOf<InboxAction>()
        setScreen(
            state = InboxUiState(isLoading = false, errorRes = R.string.inbox_error_body),
            onAction = { actions += it },
        )
        composeRule.onNodeWithText("Could not load messages").assertIsDisplayed()
        composeRule.onNodeWithText("Retry").performClick()
        assertThat(actions).containsExactly(InboxAction.Retry)
    }

    @Test
    fun `empty state explains what will appear`() {
        setScreen(state = InboxUiState(isLoading = false, messages = emptyList()))
        composeRule.onNodeWithText("Inbox zero").assertIsDisplayed()
        composeRule.onNodeWithText("New threads will appear here.").assertIsDisplayed()
    }

    @Test
    fun `compact selection shows the detail with a back affordance`() {
        val actions = mutableListOf<InboxAction>()
        setScreen(state = previewState(selectedId = "1"), onAction = { actions += it })
        // The subject appears twice (top bar + headline), so assert on the body instead.
        composeRule.onNodeWithText(
            "The adaptive layout spec is ready. The list-detail pattern uses 600dp and 840dp breakpoints.",
        ).assertIsDisplayed()
        composeRule.onNodeWithText("Maya Chen").assertIsDisplayed()
        composeRule.onNodeWithContentDescription("Back").performClick()
        assertThat(actions).containsExactly(InboxAction.ClearSelection)
    }

    @Test
    @Config(qualifiers = "w1280dp-h800dp-mdpi")
    fun `expanded layout shows list and placeholder side by side`() {
        setScreen(contentType = ContentType.Expanded)
        composeRule.onNodeWithText("Maya Chen").assertIsDisplayed()
        composeRule.onNodeWithText("Select a message").assertIsDisplayed()
    }

    @Test
    fun `every clickable node meets the 48dp minimum touch target`() {
        setScreen()
        val minPx = with(composeRule.density) { 48.dp.toPx() }
        val nodes = composeRule.onAllNodes(hasClickAction()).fetchSemanticsNodes()
        assertThat(nodes).isNotEmpty()
        nodes.forEach { node ->
            // Layout size can be 40dp for an IconButton: Material enforces the 48dp minimum
            // through an expanded touch target, which Compose reports as touchBoundsInRoot.
            val touch = node.touchBoundsInRoot
            assertWithMessage("touch target of ${node.config}")
                .that(touch.width)
                .isAtLeast(minPx)
            assertWithMessage("touch target of ${node.config}")
                .that(touch.height)
                .isAtLeast(minPx)
        }
    }

    @Test
    fun `row actions sit at the end in LTR`() {
        setScreen()
        val root = composeRule.onRoot().getUnclippedBoundsInRoot()
        val star = composeRule.onAllNodesWithContentDescription("Star message")[0]
            .getUnclippedBoundsInRoot()
        val starCenter = (star.left.value + star.right.value) / 2f
        assertWithMessage("LTR star center").that(starCenter)
            .isGreaterThan(root.right.value / 2f)
    }

    @Test
    fun `row actions sit at the start in RTL`() {
        composeRule.setContent {
            DeviceConfigurationOverride(DeviceConfigurationOverride.Companion.LayoutDirectionOverride(LayoutDirection.Rtl)) {
                ThreadlineTheme(darkTheme = false, dynamicColor = false) {
                    InboxScreen(
                        state = previewState(),
                        filter = InboxFilter.All,
                        contentType = ContentType.Compact,
                        onAction = {},
                        nowMillis = PreviewNow,
                    )
                }
            }
        }
        val root = composeRule.onRoot().getUnclippedBoundsInRoot()
        val star = composeRule.onAllNodesWithContentDescription("Star message")[0]
            .getUnclippedBoundsInRoot()
        val starCenter = (star.left.value + star.right.value) / 2f
        assertWithMessage("RTL star center").that(starCenter)
            .isLessThan(root.right.value / 2f)
    }

    @Test
    fun `200 percent font scale keeps content readable`() {
        composeRule.setContent {
            DeviceConfigurationOverride(DeviceConfigurationOverride.Companion.FontScale(2f)) {
                ThreadlineTheme(darkTheme = false, dynamicColor = false) {
                    InboxScreen(
                        state = previewState(),
                        filter = InboxFilter.All,
                        contentType = ContentType.Compact,
                        onAction = {},
                        nowMillis = PreviewNow,
                    )
                }
            }
        }
        composeRule.onNodeWithText("Maya Chen").assertIsDisplayed()
        composeRule.onNodeWithText("Threadline v1 design review").assertIsDisplayed()
        val row = composeRule.onNodeWithText("Maya Chen").getUnclippedBoundsInRoot()
        assertWithMessage("row grows with font scale").that((row.bottom - row.top).value)
            .isAtLeast(48f)
    }
}
