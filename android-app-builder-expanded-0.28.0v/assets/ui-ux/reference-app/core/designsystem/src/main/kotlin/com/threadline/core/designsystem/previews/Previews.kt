// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.designsystem.previews

import android.content.res.Configuration
import androidx.compose.ui.tooling.preview.Preview

/**
 * Multipreview annotations: one annotation on a composable expands into the full matrix in
 * Android Studio. Device specs follow the "spec:width=…dp,height=…dp,dpi=…" grammar so they
 * stay readable in code review (same approach as Now in Android's `DevicePreviews`).
 */
@Preview(name = "Phone", device = "spec:width=411dp,height=891dp,dpi=420", showBackground = true)
@Preview(name = "Phone landscape", device = "spec:width=891dp,height=411dp,dpi=420", showBackground = true)
@Preview(name = "Foldable", device = "spec:width=673dp,height=841dp,dpi=420", showBackground = true)
@Preview(name = "Tablet", device = "spec:width=1280dp,height=800dp,dpi=240", showBackground = true)
@Preview(name = "Desktop", device = "spec:width=1920dp,height=1080dp,dpi=160", showBackground = true)
annotation class DevicePreviews

/** Light and dark rendering of the same composable. */
@Preview(name = "Light", uiMode = Configuration.UI_MODE_NIGHT_NO, showBackground = true)
@Preview(name = "Dark", uiMode = Configuration.UI_MODE_NIGHT_YES, showBackground = true)
annotation class ThemePreviews

/** 200 % font scale – the accessibility stress case every screen must survive. */
@Preview(name = "Font scale 2.0", fontScale = 2f, showBackground = true)
annotation class LargeFontPreview
