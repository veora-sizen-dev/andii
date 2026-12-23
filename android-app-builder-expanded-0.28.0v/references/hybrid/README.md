# 1. Hybrid Axis — 0.27.0v

Verified stack (2026-12-23, see SOURCES.md): Flutter 3.50.4 stable (Dart 3.14.4, 21 Dec 2026), React Native 0.89 latest stable (New Architecture, TurboModules), Kotlin Multiplatform (Kotlin 2.5.x, Kotlin/Native + optional Compose Multiplatform). MAUI and Ionic/Capacitor remain secondary/deferred tiers.

Skills on this axis: B-02 kmp-shared-module-scaffolder, H-03 hybrid-web-shell-coordinator, P-24-01/P-24-02 scaffolders, P-24-03 framework-picker-wizard, P-24-06 platform-channel-designer, P-24-07 kmp-export-surface-freezer, P-24-10 swift-kotlin-bridge-auditor, X-08 hybrid-framework-decision-recorder, X-09 kmp-shared-core-designer.

Rules: every cross-boundary contract is versioned (P-24-06); KMP exports are frozen and hash-checked (P-24-07); the framework choice is recorded as an ADR with owned bridges (X-08); sharing targets (logic-only vs logic+UI) are decided by P-24-03 scoring, never by habit.
