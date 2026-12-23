# Hybrid Source Evidence

| Source | Adopted pattern | Boundary |
|---|---|---|
| https://github.com/jetbrains/compose-multiplatform | Shared declarative UI for Android/iOS with native API access | Version and target compatibility must be revalidated; web is not part of this mobile claim |
| https://github.com/Kotlin/kmp-basic-sample | Separate `shared`, `androidApp`, and `iosApp`; expect/actual; shared and platform tests | Basic sample, not production architecture |
| https://touchlab.co/kmmbridge-quick-start | Versioned Android/iOS publication, XCFramework/SPM/CocoaPods options, direct Xcode integration | Tooling and publishing credentials remain environment-specific |
| https://maestro.dev/ | Human-readable cross-platform Android/iOS UI flows and CI/cloud distinction | A flow definition is not execution evidence |
| https://fastlane.tools/ | Cross-platform build/release automation, screenshots, signing, beta, store lanes | Secrets, certificates, Apple/Google accounts, and store approvals remain external |

These sources inform interfaces and evidence categories. No foreign source code or dependency is copied into this skill.
