# 1. Coverage Matrix — 0.28.0v (Cycle 4, deferred-tier scaffolders)

Maturity: `none` → `basic` (documented/scaffolded) → `verified` (executed dry-run/test here) → `production-grade` (live-verified on real toolchain).

| Stack | Plan | Arch | Build | Test | Security | Release |
|---|---|---|---|---|---|---|
| iOS Swift/SwiftUI | verified (A-02, P-24-03) | verified (B-03) | verified dry-run (C-02) | verified dry-run (D-02) | basic (E-01) | verified dry-run (F-01) |
| iOS UIKit/Obj-C legacy | basic | basic | basic | basic | basic | basic |
| Android Kotlin/Compose | verified | verified (B-04) | verified (C-01) | verified (D-01) | verified (E-01) | verified (F-01) |
| Android Views legacy | basic | basic | basic | basic | basic | basic |
| KMP/CMP | verified (B-02) | verified (P-24-07) | basic | basic | basic (P-24-10) | basic |
| Flutter/Dart | verified (P-24-03) | verified (P-24-01, P-24-06) | verified dry-run (P-24-12) | verified dry-run (P-24-17, P-24-19) | verified (P-24-22/23/25) | verified (P-24-27) |
| React Native/TS | verified (P-24-03) | verified (P-24-02, P-24-06) | verified dry-run (P-24-13) | verified dry-run (P-24-18, P-24-19) | verified (P-24-22/23/24/26) | verified (P-24-28, P-24-30) |
| .NET MAUI (deferred) | basic | basic | verified dry-run (Y-01) | basic (P-24-25) | basic (P-24-25) | verified (P-24-29) |
| Ionic/Capacitor (deferred) | basic | basic | verified dry-run (Y-02) | basic | verified (P-24-24) | verified (P-24-29, P-24-30) |
| Backend/SaaS | verified (A-01) | verified (B-01, P-24-11) | verified (F-03) | verified (D-03) | verified (E-04) | verified (F-04) |

Cycle 3 deepened all four axes (Android DI/data/release, iOS concurrency/privacy/StoreKit, Hybrid ADR/KMP core, SaaS tenancy/billing/versioning/privacy/backup, Shared CI/CD governance). Cycle 4 closed the deferred-tier Build cells (Y-01/Y-02 dry-run verified). Remaining lowest cells: live toolchain verification (needs macOS/Android SDK/Flutter SDK/dotnet machines) — honestly unverified-live here.
