// Copyright 2026 Threadline. Licensed under the Apache License, Version 2.0.
package com.threadline.app

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.remember
import com.threadline.core.data.FakeMessageRepository
import com.threadline.core.designsystem.theme.ThreadlineTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        // Edge-to-edge is the default on Android 15+; opting in explicitly keeps older
        // versions consistent and lets Compose handle the insets.
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        setContent {
            ThreadlineTheme {
                // In a production app this comes from a DI graph; here the fake keeps the
                // reference app dependency-free and deterministic.
                val repository = remember { FakeMessageRepository() }
                ThreadlineApp(repository = repository)
            }
        }
    }
}
