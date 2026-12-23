// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.feature.inbox

import androidx.navigation3.runtime.NavKey
import kotlinx.serialization.Serializable

/**
 * Navigation 3 destination for the inbox.
 *
 * Keys are [Serializable] so `rememberNavBackStack` can persist the back stack across
 * configuration changes and process death. The filter is part of the key, which means each
 * tab gets its own entry-scoped ViewModel and SavedStateHandle.
 */
@Serializable
data class InboxKey(val filter: InboxFilter = InboxFilter.All) : NavKey
