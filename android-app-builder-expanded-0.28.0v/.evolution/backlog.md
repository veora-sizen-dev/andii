# 1. Backlog — 0.28.0v

## Approved-but-unimplemented
None. Y-01/Y-02 implemented and verified this cycle.

## Deferred (with reason)
- Live-verification cycle (macOS + JDK + Flutter SDK + dotnet machines) — toolchains absent in this sandbox; dry-run verified, honestly BLOCKED live. Still the highest-value next cycle.
- Capacitor 9.x line adoption — exists (9.2.1) but Latest stable remains 8.7.2; pin 9.x only via ADR (Y-02 floor note).
- .NET 11 adoption — tracked, not pinned; .NET 10 LTS is the verified floor.
- Supabase/Firebase bundled backend patterns — scored 70/68 (review band); recorded, not integrated.
- Objective-C authoring capability — maintenance-only.

## Rejected (with reason)
- Bundling hosted-backend SDKs/secrets into the offline package — rejected: compatibility + leakage risk.
- Pinning .NET 9/8 — rejected: EOL 2026-11-10 (official releases-index).
