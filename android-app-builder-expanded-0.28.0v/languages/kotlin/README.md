# Kotlin — language pack (0.24.0)

**Pinned:** Kotlin 2.0 (JDK 17+) · **Package manager:** Gradle (Kotlin DSL) / Maven
**Linters:** detekt (detekt.yml) · **Formatters:** ktlint (.editorconfig)

## Idiomatic style
- Prefer immutable vals, data classes, sealed types for states.
- Coroutines structured concurrency; no GlobalScope.
- Explicit API visibility; internal by default for modules.

## Common pitfalls
- !! force-unwrap NPEs.
- Blocking calls on Main dispatcher.
- Leaking Context/Activity in singletons.
- God ViewModels doing IO.

## Concurrency
- suspend + Flow; Dispatchers.IO for blocking IO.
- Cancellation cooperative; check ensureActive in loops.

## Memory
- Lifecycle-aware collection (repeatOnLifecycle).
- Weak refs only via platform interop needs.

## Null-safety
- Nullable types at boundaries; smart casts; Elvis over !!.

## Lint / format / test
- Lint: detekt (detekt.yml)
- Format: ktlint (.editorconfig)
- Test: ./gradlew test (JVM) / connectedAndroidTest (instrumented) via D-01
- Gate skill: D-06 (lint-format-gate) + D-08 (coverage)

## OS notes
Android/KMP-JVM builds run on macOS/Linux/Windows with JDK 17+; iOS KMP targets need macOS.

## Verify
Run `scripts/verify-env.sh` (or `.py` fallback). Missing toolchains FAIL with install hints — never a silent pass.
