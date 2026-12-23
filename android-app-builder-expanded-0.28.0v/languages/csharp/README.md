# C# (.NET MAUI, optional/deferred) — language pack (0.24.0)

**Pinned:** C# 12 / .NET 8 · **Package manager:** NuGet / dotnet CLI
**Linters:** dotnet format + StyleCop/analyzers (Directory.Build.props) · **Formatters:** dotnet format

## Idiomatic style
- Nullable enable; records for DTOs; async all the way (no .Result/.Wait).
- MVVM via CommunityToolkit.Mvvm; handlers minimised.

## Common pitfalls
- Sync-over-async deadlocks.
- Leaking HttpClient instances (use IHttpClientFactory).
- Platform code in shared library (Phase 2 rules).

## Concurrency
- ConfigureAwait discipline in libraries; CancellationToken propagation.
- UI thread marshaling via platform dispatchers.

## Memory
- Dispose/IAsyncDisposable for handles; WeakEvent patterns where needed.

## Null-safety
- Nullable reference types on; null-forgiving ! only with proof.

## Lint / format / test
- Lint: dotnet format + StyleCop/analyzers (Directory.Build.props)
- Format: dotnet format
- Test: dotnet test (xUnit)
- Gate skill: D-06 (lint-format-gate) + D-08 (coverage)

## OS notes
Android builds on macOS/Linux/Windows; iOS MAUI builds require macOS + Xcode.

## Verify
Run `scripts/verify-env.sh` (or `.py` fallback). Missing toolchains FAIL with install hints — never a silent pass.
