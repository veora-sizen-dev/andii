# Android SaaS client extension (0.11.0)

This is an additive playbook for a multi-feature native Android SaaS client using Kotlin, Jetpack Compose, Material 3, MVVM/MVI, Coroutines/Flow, Hilt, Navigation 3, Room, DataStore, and WorkManager. It extends—not replaces—the existing Threadline reference app and the prior UI/UX, backend, architecture, and agent-intelligence material.

## Start here

1. Read `architecture-contracts.md` before creating a module.
2. Read `offline-sync.md` before adding a write path or worker.
3. Read `session-security.md` before handling credentials, tokens, or tenant context.
4. Read `typed-navigation.md` before adding a destination or deep link.
5. Read `adaptive-layouts.md` before implementing a screen that must support phone, tablet, split-screen, or foldables.
6. Use `templates/feature-module/` as a minimal contract; adapt names and dependencies to the existing version catalog.
7. Run the verification checklist in `testing-and-verification.md`; do not claim an Android build passed unless it was executed.

## Threadline baseline

Threadline remains the executable local reference for this pack: six modules, immutable MVI contracts, `StateFlow`, buffered one-shot effects, `SavedStateHandle` selection, serializable `NavKey` destinations, explicit `NavDisplay` back-stack ownership, repository interfaces with cold `Flow` reads and `Result` writes, and adaptive list-detail UI. The extension adds production SaaS concerns around those patterns: feature APIs, a Room-backed source of truth, authenticated sync, conflict policy, worker constraints, and test doubles.

## Source boundary

The comparison and version evidence are in `evidence/reference-comparison-0.11.0.md` and `evidence/source-versions-0.11.0.json`. Upstream code remains reference material; no upstream repository was copied into the package. Licenses are recorded per source. Version recommendations are reconciled against the existing Threadline catalog in `assets/ui-ux/reference-app/gradle/libs.versions.toml`, not pasted wholesale from another project.
