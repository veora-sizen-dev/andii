# Reference comparison and evidence (0.11.0)

Research date: 2026-12-12. Sources were inspected selectively, not vendored.

| Source | Adopted pattern | Deliberately not copied | License/evidence |
|---|---|---|---|
| Android Compose docs | Compose as recommended native UI; Material 3; adaptive layouts; state and testing guidance | No claim that a specific library version is implied by landing-page docs | Android Developers documentation; source URL recorded in JSON |
| Now in Android | Fully modularized app; repository interfaces; Hilt test replacement; real DataStore/test doubles; screenshot and variant-aware testing; adaptive UI | Do not flatten Threadline into NIA; no wholesale catalog replacement | Apache-2.0; README and current catalog inspected |
| Architecture Samples | Compose single activity; ViewModel per feature; Flow/coroutines; Room + fake remote; repository; Hilt; unit/integration/e2e tests | It is not a production auth/backend template; do not infer SaaS session policy from it | Apache-2.0; README inspected |
| Compose Samples / Reply | Material 3 adaptive navigation; phone/tablet/foldable layouts; UI testing | Existing Threadline custom adaptive container remains the default when it meets needs | Apache-2.0; README and Reply build file inspected |
| Hilt Android guide | `@HiltAndroidApp`, `@AndroidEntryPoint`, constructor injection, modules, Java 17, Hilt 2.57.1 example | Hilt guide example version is not automatically the package recommendation; NIA catalog evidence is newer in this snapshot | Android Developers documentation; version example recorded |

Key reconciliation: official architecture guidance makes Room/local database the SSOT for offline-first application data and assigns repositories responsibility for resolving multiple data sources. Threadline already provides the UI-side UDF/MVI shape; this extension connects it to tenant-scoped local persistence and explicit sync/conflict policy without inventing pass-through domain layers.
