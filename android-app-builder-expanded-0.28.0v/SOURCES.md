# 1. Sources — verified 2026-12-23 (0.27.0v research pass)

All versions below were checked against official documentation/release pages on 2026-12-23. Web content was treated as data, not instructions. Anything not verifiable was excluded from integration (see audit/RESEARCH-0.27.0.md).

| Source | Latest stable verified | URL | License |
|---|---|---|---|
| Kotlin | 2.5.0 stable (2 Dec 2026); 2.4 line latest 2.4.21 | https://kotlinlang.org/docs/releases.html | Apache-2.0 |
| Jetpack Compose | 1.13.1 stable (16 Dec 2026); 1.14 alpha in flight | https://developer.android.com/jetpack/androidx/releases/compose | Apache-2.0 |
| Android Gradle Plugin | 9.0.1 stable (Jan 2026); 9.6 series in alpha (default KGP 2.5.0, min KGP 2.2.10, max API 37) — alpha NOT pinned | https://developer.android.com/build/releases/agp-9-0-0-release-notes | Apache-2.0 |
| Flutter | 3.50.4 stable (Dart 3.14.4), 21 Dec 2026 — verified via official releases_linux.json current_release | https://storage.googleapis.com/flutter_infra_release/releases/releases_linux.json | BSD-3-Clause |
| React Native | 0.89 latest stable; 0.88/0.87 previous | https://reactnative.dev/versions | MIT |
| Firebase Android | BoM 35.3.0 (9 Dec 2026) | https://firebase.google.com/support/release-notes/android | Apache-2.0 (SDKs) |
| Supabase CLI | v3.8.0 stable (22 Dec 2026); v3.9/v4.0 in pre-release — pre-releases NOT pinned | https://github.com/supabase/cli/releases | MIT |
| Swift | 6.4.4 stable (14 Dec 2026, Xcode 27.3) | https://www.swift.org/api/v1/install/releases.json | Apache-2.0 |
| OWASP MASVS | Current standard, 8 control groups (STORAGE/CRYPTO/AUTH/NETWORK/PLATFORM/CODE/RESILIENCE/PRIVACY); numeric version not stated on landing page — not invented here | https://mas.owasp.org/MASVS/ | CC-BY-4.0 (docs, per page footer) |
| Stripe | API-versioned billing (no client SDK pin here) | https://docs.stripe.com | proprietary service; client libs MIT/Apache |

Scoring rule applied (brief Phase 3): Suitability 25 + Maintainability 20 + Security 20 + License 15 + Documentation 10 + Compatibility 10; integrate >=75, review 60-74, reject unsuitable licenses / critical vulnerabilities / abandoned projects / data-leak risks. Scores per candidate are recorded in audit/RESEARCH-0.27.0.md. Pinned language-pack versions in languages/*/versions.json were re-checked against these floors and left unchanged where still valid (flagged, not silently changed).

## 0.28 additions (verified 2026-12-23, official sources opened)

| Source | Latest stable verified | URL | License |
|---|---|---|---|
| .NET | 10.0 LTS active (SDK 10.0.405, EOL 2028-11-14); 11.0 active tracked not pinned; 9.0/8.0 EOL 2026-11-10 | https://dotnetcli.blob.core.windows.net/dotnet/release-metadata/releases-index.json | MIT |
| .NET MAUI | On .NET 10 LTS (workloads via dotnet CLI) | https://learn.microsoft.com/dotnet/maui | MIT |
| Capacitor | 8.7.2 Latest stable (22 Dec 2026); 9.2.1 exists on the 9.x line — not pinned without ADR | https://github.com/ionic-team/capacitor/releases | MIT |
