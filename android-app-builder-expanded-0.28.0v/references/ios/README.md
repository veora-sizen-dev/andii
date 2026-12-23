# 1. iOS Axis — 0.27.0v

Verified stack (2026-12-23, see SOURCES.md): Swift 6.4.4 stable (14 Dec 2026), SPM, SwiftUI primary with UIKit interop, Swift Concurrency (actors/Sendable/@MainActor), Keychain protection classes, StoreKit 2, PrivacyInfo.xcprivacy required-reason APIs, TestFlight. **iOS builds require macOS + Xcode** — in this Linux sandbox iOS capabilities verify on dry-run/fixture paths and are marked unverified-live, never faked.

Skills on this axis: B-03 ios-swiftui-module-scaffolder, C-02 xcode-build-runner, D-02 ios-test-runner, P-24-15 swift-format-lint-live, X-05 ios-swift-concurrency-auditor, X-06 ios-privacy-storage-release, X-07 ios-storekit-entitlement-designer.

Rules: unstructured Tasks must not capture non-Sendable mutable state; secrets use explicit Keychain protection classes (never default for refresh tokens); PrivacyInfo manifest declares every required-reason API; entitlements are verified server-side.
