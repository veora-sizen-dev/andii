// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.app

import androidx.compose.ui.test.assertCountEquals
import androidx.compose.ui.test.assertIsDisplayed
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onAllNodesWithContentDescription
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.threadline.core.data.FakeMessageRepository
import com.threadline.core.designsystem.theme.ThreadlineTheme
import com.threadline.core.ui.ContentType
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Tests the real navigation graph (Navigation 3 NavDisplay + back stack) and the adaptive
 * navigation container, with the same fake repository the app uses.
 */
@RunWith(AndroidJUnit4::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
class ThreadlineAppTest {

    @get:Rule
    val composeRule = createComposeRule()

    private val fixedNow = 1_767_225_600_000L

    private fun setApp(contentType: ContentType = ContentType.Compact) {
        composeRule.setContent {
            ThreadlineTheme(darkTheme = false, dynamicColor = false) {
                ThreadlineApp(
                    repository = FakeMessageRepository(now = { fixedNow }, latencyMillis = 0),
                    contentType = contentType,
                )
            }
        }
    }

    @Test
    fun `bottom bar switches between inbox and starred tabs`() {
        setApp()
        composeRule.onNodeWithText("Maya Chen").assertIsDisplayed()

        composeRule.onNodeWithText("Starred").performClick()

        composeRule.onNodeWithText("Priya Nair").assertIsDisplayed()
        composeRule.onNodeWithText("Maya Chen").assertDoesNotExist()
    }

    @Test
    fun `starring a message makes it appear in the starred tab`() {
        setApp()
        composeRule.onAllNodesWithContentDescription("Star message")[0].performClick()
        composeRule.onNodeWithText("Starred").performClick()
        composeRule.onNodeWithText("Maya Chen").assertIsDisplayed()
    }

    @Test
    fun `compact row click opens the detail and back returns to the list`() {
        setApp()
        composeRule.onNodeWithText("Threadline v1 design review").performClick()
        composeRule.onNodeWithText("matching the Material 3", substring = true).assertIsDisplayed()

        composeRule.onNodeWithContentDescription("Back").performClick()

        // Back to the list: the body is gone and the row is visible again. ("Inbox" itself
        // matches both the screen title and the bottom-bar item, so it is not a good probe.)
        composeRule.onNodeWithText("matching the Material 3", substring = true).assertDoesNotExist()
        composeRule.onAllNodesWithText("Maya Chen").assertCountEquals(1)
    }

    @Test
    @Config(qualifiers = "w1280dp-h800dp-mdpi")
    fun `expanded windows use a navigation rail and a two-pane layout`() {
        setApp(ContentType.Expanded)
        // "Inbox" appears twice: navigation rail label + list pane title.
        composeRule.onAllNodesWithText("Inbox").assertCountEquals(2)
        composeRule.onNodeWithText("Select a message").assertIsDisplayed()
        composeRule.onNodeWithText("Maya Chen").assertIsDisplayed()
    }
}
