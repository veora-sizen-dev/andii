# 1. Research & Scoring — 0.27.0v (2026-12-23)

Official sources consulted (Android Developers, Kotlin, Swift.org, Flutter, React Native, Firebase, Supabase GitHub, OWASP MAS). Verified latest stables are recorded in SOURCES.md with links/dates/licenses. GitHub/skills.sh candidates were screened only through the official release pages above; no unverified third-party skill was integrated.

## 1.1 Scoring (Suitability 25 / Maintainability 20 / Security 20 / License 15 / Documentation 10 / Compatibility 10)

| Candidate | Score | Decision | Rationale |
|---|---|---|---|
| Kotlin 2.5.0 + Compose 1.13.1 (axis pins) | 92 | Integrate (X-04 floors) | Official, Apache-2.0, actively maintained; verified 2026-12-23 |
| AGP 9.0.1 built-in Kotlin | 88 | Integrate (X-04) | Official stable Jan 2026; 9.6 alpha (default KGP 2.5.0) not pinned |
| Hilt (Jetpack, via AndroidX) | 90 | Integrate (X-01) | First-party DI, Apache-2.0 |
| Room/DataStore/WorkManager | 91 | Integrate (X-02) | First-party Jetpack, offline-first standard |
| R8 + Baseline Profiles | 89 | Integrate (X-03) | First-party release/perf toolchain |
| Swift 6.4.4 concurrency + Keychain + StoreKit 2 | 90 | Integrate (X-05..07) | First-party Apple stack; 6.4.4 verified 14 Dec 2026 |
| Flutter 3.50.4 / RN 0.89 / KMP | 87-90 | Integrate (existing + X-08/09) | Official stables, permissive licenses; verified 2026-12-23 |
| Stripe billing domain design | 82 | Integrate (X-11) | Service is proprietary; design uses public API contracts, keys stay in user custody |
| Supabase / Firebase as bundled backends | 70 / 68 | Review only — NOT bundled | Viable options recorded in SOURCES.md; bundling a hosted backend into an offline skill package scores low on Compatibility and risks lock-in/leakage |
| OWASP MASVS (current, 8 groups) | 95 | Integrate (shared baseline) | Industry standard, CC-BY-4.0 docs per official page; numeric version not stated there — none invented |

Rejected: any candidate with non-permissive copyleft/commercial-restrictive license for redistributable guidance code, unmaintained repos, or requiring embedded secrets — none met the >=75 bar with clean licensing, so none were integrated beyond the first-party stacks above.
