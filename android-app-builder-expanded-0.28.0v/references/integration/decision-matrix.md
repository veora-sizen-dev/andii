# Decision Matrix — stack selection

Score each option 1–5 per criterion (A-02 automates scoring; this table is the human rubric).
Weights default equal; adjust in the ADR with rationale.

| Criterion | Native (SwiftUI + Compose) | KMP shared logic + native UI | KMP/CMP shared UI | Flutter | React Native (TS) | MAUI / Capacitor (deferred) |
|---|---|---|---|---|---|---|
| Team skills fit | Needs both Swift+Kotlin depth | Kotlin depth + thin native shells | Kotlin depth, UI in Compose | Dart depth | JS/TS depth | C# / Web depth |
| UI fidelity | Highest (platform-exact) | Highest | Good, verify via D-05 | High (custom render) | High (native views) | Web-bound |
| Code sharing | Contracts only | Logic+data (sweet spot) | Logic+UI | Logic+UI (Dart only) | Logic (TS) + native modules | Logic (web/C#) |
| Performance ceiling | Highest | Highest | High | High | High (New Arch) | Lowest |
| Native API access | Direct | Direct (adapters) | Via expect/actual | Platform channels | Native/Turbo modules | Plugins/bridge |
| Time-to-market | Slowest (two UIs) | Medium | Medium-fast | Fast (one UI) | Fast | Fastest for web |
| Maintenance cost | Two UI codebases | Shared logic amortises | One UI + platform QA | One UI + channel upkeep | One UI + module upkeep | Web upkeep + shell reviews |

Hard constraints (override scores):
- iOS builds require macOS + Xcode. No exceptions, no Linux workarounds.
- Store-sensitive flows (payments, accounts, subscriptions) need native fallbacks in hybrid shells (H-03).
- Shared UI forbidden where D-05 parity/a11y/perf evidence fails (E8 rule, H-01 gate).
