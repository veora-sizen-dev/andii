# 1. Capability Inventory & Gap Matrix — 0.26.0v baseline (Phase 1 audit)

Baseline: 79 skills (planning 8, architecture 10, build 9, testing 15, security 12, deployment 11, cross-platform 9, monitoring 5), 9 framework modules, 6 language packs, 4,537 files. Zero broken references after the 0.24 fixes; no duplicate skill folders.

| Axis area | Present | Missing (→ 0.27) | Obsolete | Duplicate |
|---|---|---|---|---|
| Android DI/data/perf | B-04, B-06 (abstract) | Hilt wiring, Room/DataStore/WorkManager design, R8/Baseline, version-compat checker | — | — |
| iOS concurrency/privacy/StoreKit | B-03, E-06 contract | Concurrency auditor, PrivacyInfo/Keychain/TestFlight validator, StoreKit 2 designer | — | — |
| Hybrid decision/core | P-24-03 scores, B-02 scaffold | Hybrid ADR recorder, KMP shared-core designer | — | — |
| SaaS tenancy/billing/i18n/privacy/backup | B-01, B-07, E-03 | Multitenancy+RBAC, Stripe billing, API versioning/i18n, GDPR+18-07, backup/observability | — | — |
| Shared CI/CD security release | F-01/F-03 per-stack | Unified gate governance (X-15) | — | — |

No obsolete items required replacement; nothing was deleted or shortened (accumulation rule). Supabase/Firebase scored below the integration bar for bundling (see RESEARCH-0.27.0.md) and were recorded as evaluated options instead.
