// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.core.ui

import android.text.format.DateUtils
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember

/**
 * Locale-aware relative timestamp ("4 min. ago"), abbreviated for dense list rows.
 *
 * [nowMillis] is a parameter so tests and screenshot baselines can freeze time. The Android
 * framework formatter (not a hard-coded string) keeps the label localized for free.
 */
@Composable
fun rememberRelativeTime(thenMillis: Long, nowMillis: Long = System.currentTimeMillis()): String =
    remember(thenMillis, nowMillis) {
        DateUtils.getRelativeTimeSpanString(
            thenMillis,
            nowMillis,
            DateUtils.MINUTE_IN_MILLIS,
            DateUtils.FORMAT_ABBREV_RELATIVE,
        ).toString()
    }
