# Hybrid Mobile Foundation — Android + iOS

This domain extends the Android builder into a dual-platform development environment. Kotlin Multiplatform/Compose Multiplatform is the preferred shared-code seam when the product benefits from shared Kotlin contracts or UI; native Android and Swift/iOS remain first-class escape hatches. Do not force shared UI where platform conventions, accessibility, performance, or native APIs make native code superior.

The hybrid boundary is: shared domain models, API contracts, serialization, validation, policy, sync rules, and optionally UI; platform adapters own lifecycle, permissions, notifications, background execution, secure storage, signing, and store integration.

Use `compatibility-matrix.json` before selecting a stack. Use `validate_contract.py` for offline structural checks. No file in this domain installs SDKs, runs Gradle/Xcode, accesses signing keys, or claims a live build.
