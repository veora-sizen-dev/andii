# Interop Contracts

## KMP ↔ SwiftUI / Compose
- `expect` declarations in commonMain; `actual` in androidMain/iosMain (B-02 generates pairs).
- Shared types cross as immutable DTOs (B-06 schemas); never pass platform objects across.
- Errors cross as the shared error model (consistency doc), never as exceptions with platform types.
- Lifecycle: shared code is lifecycle-free; hosts drive start/stop from native adapters.

## Flutter platform channels
- Dart interfaces first; MethodChannel/EventChannel implementations live in android/ios folders.
- Payloads versioned (`v1` envelope with `type` field); unknown types fail closed.
- Channel surface reviewed by E-07 (plugin licences/pins) and H-01 (parity registration).

## React Native native modules / TurboModules
- TS interface (spec) first; TurboModule spec (codegen) preferred on New Architecture.
- Native modules own threads/permissions; JS layer receives DTOs + shared errors only.
- Legacy native modules require A-02 ADR exception.

## Swift/Kotlin bridging (UIKit/legacy interop)
- Obj-C confined behind Swift protocols; bridging headers audited (no secrets, no raw pointers across).
- Kotlin/Native framework exports: freeze API surface via B-02 parity manifest; version with app releases.
