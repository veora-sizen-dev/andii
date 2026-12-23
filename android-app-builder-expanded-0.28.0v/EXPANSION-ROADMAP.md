# Expansion Roadmap

## Target state

Turn `android-app-builder` into a provenance-first, host-portable Android engineering skill whose UI/UX, backend, source-library, and evaluation surfaces remain independently usable while every capability claim has a source, version/license context, execution boundary, and reproducible test evidence.

## Phase 1 — Baseline and integrity (completed in this checkpoint)

- Add complete pre-expansion hash inventory and package metadata.
- Add duplicate, dependency, license/version, and evidence indexes.
- Add source registry for embedded archives and repository evidence.
- Add host compatibility matrix with verified, adapter-needed, and untested states.
- Preserve all prior files and record the converter-validator gap.

## Phase 2 — Host adapters and contract tests (next)

1. Define a small portable contract: discovery metadata, skill root, relative resource resolution, safe script invocation, permissions, and evidence output.
2. Add isolated adapter manifests for Claude Code, Codex, Cursor, OpenCode, and Google AI Studio; keep Manus `.skill` as the canonical package.
3. Add duplicate-ID detection across `SKILL.md` sources before any host adapter is merged.
4. Add one offline contract test per host that validates packaging/layout only; label live-host tests separately.
5. Add feature flags for host-specific metadata so the canonical skill behavior is unchanged when an adapter is absent.

## Phase 3 — Drift and supply-chain verification

1. Add a deterministic upstream-source registry with pinned commit/tag, retrieval date, license, and receiving module.
2. Add version drift checks for Android Gradle Plugin, Kotlin, Compose, Navigation, Node, NestJS, and backend runtime dependencies.
3. Parse lockfiles for transitive licenses and produce an SPDX-oriented report; do not infer licenses from filenames alone.
4. Add archive safety checks for symlinks, path traversal, executable permissions, secret patterns, and nested archive inventory.

## Phase 4 — Fresh execution evidence

1. Execute UI/UX static tooling in a controlled Python environment.
2. Execute backend Python tooling tests without network or credentials.
3. In an Android SDK environment, run reference-app build/tests/lint and record exact tool versions.
4. In a disposable backend environment, rerun service, SQL, and Keycloak tests; record environment and redacted logs.
5. Test host adapters in isolated fixtures and update the compatibility matrix only from observed evidence.

## Phase 5 — Autonomous engineering expansion

1. Add a task router that chooses native Android, UI/UX, backend, quality/release, and host-adapter surfaces from explicit request signals.
2. Add a change-plan/evidence template that requires pre-change checkpoint, duplicate scan, test plan, result, and rollback path.
3. Add a regression corpus for representative prompts: new Compose screen, backend feature, dependency upgrade, accessibility audit, and release-readiness review.
4. Add cost-aware context selection using TokenEconomizer-compatible boundaries without coupling the Android skill to a specific host plugin.

## Success criteria

- No existing file deleted, rewritten, or silently merged.
- Every new capability has a stable path and machine-readable manifest entry.
- Every host claim is either documented and executed or explicitly marked untested/adapter-needed.
- At least one reproducible test or static contract check exists for each new component.
- Future agents can resume from `HANDOFF.md` without re-deriving the baseline.
