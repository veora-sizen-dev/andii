# Dependency Decision Register — 0.9.0 Global AI SaaS Android Target

| ID | Decision | Selected boundary | Rejected/deferred | Evidence and consequence |
|---|---|---|---|---|
| D-01 | Client architecture | Kotlin + Compose + modular Gradle | WebView-first; Python AI SDKs in APK | `SKILL.md:30-55`; `references/agent-intelligence/security.md:3-5`. Keeps provider credentials server-side. |
| D-02 | Identity owner | One OIDC provider; authorization code + S256 PKCE; public Android client | multiple IdPs, direct grants, client secrets | `SKILL.md:89-93`; backend Keycloak evidence. Requires app-link, token-store and revocation tests before release. |
| D-03 | API boundary | versioned REST/OpenAPI with typed errors, pagination, idempotency and tenant context | direct DB, ad-hoc JSON, unbounded GraphQL | backend reports and limitations. GraphQL is an explicit future decision, not an implicit dependency. |
| D-04 | Backend shape | modular monolith first; workers/events behind seams | premature microservices or two BaaS systems | `SKILL.md:89-93`; backend blueprints. Persistence/queue must replace in-memory reference stores. |
| D-05 | Local data | Room/DataStore source of truth; WorkManager durable reconciliation | network-only repository, foreground polling | official offline-first guidance. Requires explicit read-only vs write-offline product decision. |
| D-06 | AI placement | providers, sensitive prompts, vector indexes, tools, budgets and credentials behind authenticated backend | model calls and admin keys in APK | `references/agent-intelligence/security.md:3-23`. Android gets bounded job/status/approval APIs only. |
| D-07 | AI approval | exact normalized action digest + actor/resource/tenant/expiry/one-time execution persisted server-side | model Boolean, conversation text, local CLI approval | `references/agent-intelligence/security.md:7-13`. Local `safety.py` remains a fixture, not authorization. |
| D-08 | Billing authority | Play purchase token is input; backend owns entitlement state and replay-safe webhook processing | client-only unlocks or provider billing mixed with Play | backend limitations and rubric F. Consumer vs B2B seat model remains open. |
| D-09 | Realtime | FCM for notifications; authenticated WebSocket/SSE with snapshot+cursor for live data | bearer tokens in query strings, tenant payloads without auth | backend realtime guidance. Requires reconnect and token-rotation tests. |
| D-10 | Supply-chain | Scorecard for repository posture; OSV-Scanner for dependency advisories; Syft for SBOM; Trivy for vuln/misconfig/secret/license scan | treating one tool as complete assurance; installing tools during audit | official scoped sources. Tool versions, databases, inputs and findings must be recorded; no scan was run in this audit. |
| D-11 | Release security | current Play target/compile SDK, explicit exports, cleartext deny, minified signed AAB, retained mapping/SBOM | shipping debug libraries or stale target | `assets/ui-ux/reference-app/app/build.gradle.kts:27-30`; manifest lines 6-21; Android core quality and Play sources. |
| D-12 | Evidence policy | claim ledger with one evidence class and path/date/version per claim; no score before gates | inherited narrow score transfer or documentation-as-runtime proof | 0.8 audit artifacts plus `audit/ACCEPTANCE-RUBRIC-0.9.0.md`. |

## Open product decisions

1. Consumer subscription, B2B seats, or both?
2. Offline reads only, or conflict-aware offline writes?
3. Read-only AI, or side effects with durable approval?
4. Which jurisdictions, data classes, retention and residency policies apply?
5. Phone-only launch, or tablet/foldable/TV/Wear/XR contract?
