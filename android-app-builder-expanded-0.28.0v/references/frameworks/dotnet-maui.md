#  .NET MAUI (C#) — secondary/deferred

**Language/toolchain:** C# / .NET MAUI

## When to choose
- Existing .NET/C# teams; Windows+mobile single codebase explicitly required.

## When NOT to choose
- Default choice for new mobile products (deferred tier; needs A-02 justification + Phase 4 approval for full pack).

## Project scaffold
dotnet new maui; handlers/custom renderers minimised behind interfaces.

## Architecture pattern
MVVM (CommunityToolkit.Mvvm); shared logic via .NET Standard library mirroring Phase 2 rules.

## State management
SQLite (sqlite-net) + platform secure storage handlers (E-06 contract).

## Navigation
Shell routing mapped to H-02 registry.

## Networking
HttpClient + OpenAPI codegen (C-03 extension point).

## Local storage
MAUI Essentials secure storage adapter after E-07 review.

## Dependency injection
Built-in DI container at composition root.

## Testing
xUnit unit tests; UI tests deferred (Phase 4).

## Security
E-01/E-02/E-03 gates apply unchanged.

## CI/CD
F-03 with dotnet actions; iOS lane macos-only.

## Store release
F-01 lanes; signing F-02 (Apple certs / Android keystore).

## Skill integration

- Planning: A-01…A-06 · Contracts: B-01/B-06/B-07 · Scaffolds: B-02/B-03/B-04
- Build/test: C-01…C-06, D-01…D-08 · Security/privacy: E-01…E-07
- Release: F-01…F-06 · Operate: G-01…G-05 · Parity: H-01…H-04
