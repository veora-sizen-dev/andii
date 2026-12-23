// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.test.DeviceConfigurationOverride
import androidx.compose.ui.test.FontScale
import androidx.compose.ui.test.LayoutDirection as LayoutDirectionOverride
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onRoot
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.github.takahirom.roborazzi.RoborazziATFAccessibilityCheckOptions
import com.github.takahirom.roborazzi.RoborazziATFAccessibilityChecker
import com.github.takahirom.roborazzi.RoborazziATFAccessibilityChecker.CheckLevel
import com.github.takahirom.roborazzi.captureRoboImage
import com.github.takahirom.roborazzi.checkRoboAccessibility
import com.google.android.apps.common.testing.accessibility.framework.AccessibilityCheckPreset
import com.threadline.core.designsystem.theme.ThreadlineTheme
import com.threadline.core.ui.ContentType
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import org.robolectric.annotation.LooperMode

/**
 * Screenshot + Accessibility Test Framework (ATF) checks.
 *
 * Every capture first runs the ATF preset [AccessibilityCheckPreset.LATEST] on the live
 * semantics tree (touch targets, contrast, duplicate speakable text, traversal order, …) and
 * fails the build on Error-level findings; only then is the PNG recorded under
 * `src/test/screenshots`. Record with:
 *
 *   gradle recordRoborazziDebug -Probolectric.dependency.dir=/opt/robolectric-deps
 *
 * and verify in CI with `verifyRoborazziDebug` (same flags).
 */
@RunWith(AndroidJUnit4::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@LooperMode(LooperMode.Mode.PAUSED)
class InboxScreenshotTest {

    @get:Rule
    val composeRule = createComposeRule()

    private fun capture(
        name: String,
        dark: Boolean = false,
        layoutDirection: LayoutDirection? = null,
        content: @Composable () -> Unit,
    ) {
        composeRule.setContent {
            val themed = @Composable {
                ThreadlineTheme(darkTheme = dark, dynamicColor = false) {
                    Box(
                        Modifier
                            .fillMaxSize()
                            .background(MaterialTheme.colorScheme.surface),
                    ) {
                        content()
                    }
                }
            }
            if (layoutDirection == null) {
                themed()
            } else {
                DeviceConfigurationOverride(
                    DeviceConfigurationOverride.Companion.LayoutDirectionOverride(layoutDirection),
                ) {
                    themed()
                }
            }
        }
        composeRule.onRoot().checkRoboAccessibility(
            roborazziATFAccessibilityCheckOptions = RoborazziATFAccessibilityCheckOptions(
                failureLevel = CheckLevel.Error,
                checker = RoborazziATFAccessibilityChecker(
                    preset = AccessibilityCheckPreset.LATEST,
                ),
            ),
        )
        composeRule.onRoot().captureRoboImage("src/test/screenshots/$name.png")
    }

    private fun screen(
        state: InboxUiState,
        contentType: ContentType = ContentType.Compact,
    ): @Composable () -> Unit = {
        InboxScreen(
            state = state,
            filter = InboxFilter.All,
            contentType = contentType,
            onAction = {},
            nowMillis = PreviewNow,
        )
    }

    @Test
    @Config(qualifiers = "w411dp-h891dp-xxhdpi")
    fun phoneLight() {
        capture("inbox_phone_light", content = screen(previewState()))
    }

    @Test
    @Config(qualifiers = "w411dp-h891dp-xxhdpi")
    fun phoneDark() {
        capture("inbox_phone_dark", dark = true, content = screen(previewState()))
    }

    @Test
    @Config(qualifiers = "w1280dp-h800dp-mdpi")
    fun tabletTwoPane() {
        capture(
            "inbox_tablet_two_pane",
            content = screen(previewState(selectedId = "1"), ContentType.Expanded),
        )
    }

    @Test
    @Config(qualifiers = "ar-rSA-ldrtl-w411dp-h891dp-xxhdpi")
    fun arabicRtl() {
        // The test host activity does not declare supportsRtl, so the locale alone does not
        // flip the layout; override the direction explicitly while keeping the ar locale
        // qualifier for strings, plurals and date formatting.
        capture(
            "inbox_arabic_rtl",
            layoutDirection = LayoutDirection.Rtl,
            content = screen(previewState()),
        )
    }

    @Test
    @Config(qualifiers = "w411dp-h891dp-xxhdpi")
    fun fontScale200() {
        composeRule.setContent {
            DeviceConfigurationOverride(DeviceConfigurationOverride.Companion.FontScale(2f)) {
                ThreadlineTheme(darkTheme = false, dynamicColor = false) {
                    Box(
                        Modifier
                            .fillMaxSize()
                            .background(MaterialTheme.colorScheme.surface),
                    ) {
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
        }
        composeRule.onRoot().captureRoboImage("src/test/screenshots/inbox_font_scale_200.png")
    }

    @Test
    @Config(qualifiers = "w411dp-h891dp-xxhdpi")
    fun emptyState() {
        capture(
            "inbox_empty",
            content = screen(InboxUiState(isLoading = false, messages = emptyList())),
        )
    }

    @Test
    @Config(qualifiers = "w411dp-h891dp-xxhdpi")
    fun errorState() {
        capture(
            "inbox_error",
            content = screen(InboxUiState(isLoading = false, errorRes = R.string.inbox_error_body)),
        )
    }
}
