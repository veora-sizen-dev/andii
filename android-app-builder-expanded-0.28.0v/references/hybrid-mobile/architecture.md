# Hybrid Architecture

## Layers

1. **Shared contract layer:** versioned API/domain schemas, error envelopes, auth/session semantics, tenancy, idempotency, sync/conflict policy, feature flags, and test vectors.
2. **Shared implementation layer:** Kotlin Multiplatform code where the target project accepts Kotlin/Native and the dependency is verified for Android+iOS.
3. **Native adapter layer:** Android Compose/Services/WorkManager and SwiftUI/UIKit/BackgroundTasks/Keychain adapters behind narrow interfaces.
4. **Evidence layer:** platform-specific compile, unit, UI, signing, artifact, and store metadata evidence; never collapse Android evidence into iOS evidence.
5. **Release layer:** fastlane or equivalent lanes for screenshots, signing, beta, and store operations, with secrets external to source.

## Rules

- Shared code must not depend on Android-only or iOS-only APIs.
- Every expect/actual or interface adapter has an Android and iOS implementation plan.
- Every capability declares platform parity: shared, Android-only, iOS-only, or intentionally divergent.
- A green Android check is not an iOS check. A simulator run is not device, signing, store, or production evidence.
- Prefer direct Xcode integration or a documented binary publication seam; choose CocoaPods/SPM only with an explicit compatibility decision.
