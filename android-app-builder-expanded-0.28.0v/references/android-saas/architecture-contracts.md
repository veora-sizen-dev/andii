# Feature-module contracts and repository boundaries

## Module topology

Keep the existing `:app`, `:core:model`, `:core:data`, `:core:ui`, `:core:designsystem`, and `:feature:inbox` modules. Add feature modules behind stable contracts rather than moving or flattening them:

```text
:app
 ├── :core:model              stable domain/value types only
 ├── :core:data               repository interfaces, Room, DataStore, network, sync
 ├── :core:auth               session/token abstractions (optional new module)
 ├── :core:sync               WorkManager orchestration and conflict policy (optional)
 ├── :core:ui                 adaptive containers, common state views
 ├── :core:designsystem       Material 3 theme/components/tokens
 └── :feature:<name>
      ├── public contract     NavKey, entry composable, route arguments
      └── implementation       Screen, ViewModel, mapper, feature tests
```

A feature API must not expose Room entities, Retrofit DTOs, Android `Context`, or a concrete repository. The app graph depends on feature APIs and implementations; one feature must not reach into another feature's implementation package. Shared cross-feature behavior belongs in `core:*` only when there are at least two real consumers.

## Contract rules

- UI is a pure function of immutable `UiState`; intents are sealed `Action`; one-shot effects are `Channel.receiveAsFlow()` or a non-replaying `SharedFlow`.
- ViewModels receive interfaces through constructor injection. They do not construct repositories, clients, workers, or token stores.
- Repositories own the single source of truth and map DTO/entity/domain types. Reads are `Flow`; writes are `suspend` and return a typed outcome (`Result` or a domain error).
- Optional domain/use-case modules are justified only for reused or non-trivial business rules. Do not create pass-through layers.
- Room entities and DAOs stay in data implementation modules. Mappers are explicit and testable.
- All public interfaces have KDoc and stable error semantics.

## Boundary example

```kotlin
interface AccountsRepository {
    fun observeAccounts(tenantId: TenantId): Flow<List<Account>>
    suspend fun renameAccount(id: AccountId, name: String): WriteOutcome<Account>
    suspend fun refresh(tenantId: TenantId): SyncOutcome
}

sealed interface WriteOutcome<out T> {
    data class Applied<T>(val value: T) : WriteOutcome<T>
    data class Conflict<T>(val local: T, val remote: T) : WriteOutcome<T>
    data class Rejected(val error: DomainError) : WriteOutcome<Nothing>
}
```

The interface is a contract, not a promise that every feature needs a domain module. A fake implementation should implement the same interface and expose deterministic test hooks, following the Now in Android pattern.

## Dependency direction

`feature -> core:data/core:model/core:ui/core:designsystem`; `core:data -> core:model`; `core:sync -> core:data`; `app -> feature implementations`. No `core:data -> feature` dependency. Use convention plugins and a version catalog to keep module configuration consistent.
