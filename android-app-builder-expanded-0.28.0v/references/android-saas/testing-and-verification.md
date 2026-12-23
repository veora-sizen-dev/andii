# Testing and verification gates

Follow red-green-refactor for new contracts. Prefer real small test doubles over brittle interaction mocks for repositories and DataStore, as demonstrated by Now in Android. Use `runTest`, a test dispatcher, and Turbine for Flow/state behavior.

## Required layers

- **Pure unit:** mappers, conflict policy, URI parsing, reducers, validation, retry classification.
- **Repository integration:** Room in-memory database, DataStore in a temporary test location, fake network, migration tests, tenant isolation.
- **ViewModel:** initial/loading/content/empty/error/offline/conflict states, action idempotence, cancellation, effects exactly once, `SavedStateHandle` restoration.
- **Compose UI:** semantics-based assertions for each terminal state, retry, selection, accessibility, RTL, dark mode, and 200% font scale.
- **Adaptive/screenshot:** compact phone, medium tablet, expanded tablet/foldable posture; record and verify baselines on a stable Linux CI image.
- **Worker:** constraints, idempotency, retry vs failure, logout/session invalidation, conflict persistence.

## Release checklist

```text
./gradlew testDebugUnitTest
./gradlew connectedDebugAndroidTest       # when an emulator/device is available
./gradlew lintDebug
./gradlew verifyRoborazziDebug            # if screenshot tests are configured
./gradlew dependencyUpdates               # advisory; review, do not auto-apply
```

Run the smallest relevant module tasks first, then the complete matrix. Record command, environment, date, result, and known limitations under `evidence/`; never convert an unrun command into a passing claim. Static checks should include secret/token grep, dependency/license review, and dependency graph inspection for forbidden feature-to-feature edges.

## Coverage expectations

Critical sync/auth/conflict logic: 100% decision coverage target. General feature logic: 80%+ target. Generated/configuration code may be excluded with an explicit rule. Coverage is a signal, not a substitute for negative behavior tests.
