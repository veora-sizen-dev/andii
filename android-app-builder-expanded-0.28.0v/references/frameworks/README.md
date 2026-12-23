# Framework Modules — 0.24.0 (on-demand)

Root `SKILL.md` stays a router (<500 lines). Load only the module(s) for the stacks in play.
Selection: run A-02 (platform-strategy-decider) scoring, then load the winning module(s).
Cross-stack rules: `references/integration/` (decision matrix, interop, shared-code, consistency, compatibility).
Language depth: `languages/<lang>/` (pinned manifests, style, lint configs, verify scripts, samples).

- [`ios-swift-swiftui.md`](ios-swift-swiftui.md) — iOS — Swift + SwiftUI (primary)
- [`ios-uikit-objc.md`](ios-uikit-objc.md) — iOS — UIKit (legacy/interop) + Objective-C (maintenance only)
- [`android-kotlin-compose.md`](android-kotlin-compose.md) — Android — Kotlin + Jetpack Compose (primary)
- [`android-views-legacy.md`](android-views-legacy.md) — Android — View-based UI (legacy)
- [`kmp-compose-multiplatform.md`](kmp-compose-multiplatform.md) — Kotlin Multiplatform (+ Compose Multiplatform optional)
- [`flutter-dart.md`](flutter-dart.md) — Flutter (Dart)
- [`react-native-typescript.md`](react-native-typescript.md) — React Native (TypeScript)
- [`dotnet-maui.md`](dotnet-maui.md) —  .NET MAUI (C#) — secondary/deferred
- [`ionic-capacitor.md`](ionic-capacitor.md) — Ionic / Capacitor (JS/TS) — secondary/deferred
