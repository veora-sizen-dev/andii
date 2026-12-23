# 1. Research & Scoring — 0.28.0v (2026-12-23)

Official sources opened: .NET release-metadata releases-index.json, Capacitor GitHub releases + LICENSE, dotnet/maui LICENSE, plus 0.27-verified pins carried in SOURCES.md.

| Candidate | Score | Decision | Rationale |
|---|---|---|---|
| .NET MAUI scaffolder on .NET 10 LTS | 84 | Integrate (Y-01) | MIT, LTS active to 2028, closes Build=none; live build unverified-live (no dotnet here) |
| Capacitor scaffolder on 8.7.2 | 86 | Integrate (Y-02) | MIT, Latest stable, H-03 bridge gate; iOS macOS-gated |
| Capacitor 9.x line (9.2.1) | 72 | Review only | Newer line exists but Latest remains 8.7.2; adopt via ADR only |
| .NET 11.0 pin | 65 | Review only | Active but no LTS verdict recorded here; floor stays 10 LTS |
| .NET 9/8 pins | — | Reject | EOL 2026-11-10 per official index |
| Language pin refresh | 90 | Integrate | Official stables already verified in 0.27 research |
