# Dependency Decision Register — Global AI SaaS Android Target

Decisions are scoped to the target product, not a mandate to install every bundled technology. Existing package references remain authoritative where they are more specific.

| ID | Decision | Selected boundary | Alternatives rejected / deferred | Rationale and evidence |
|---|---|---|---|---|
| D-01 | Native client | Kotlin + Jetpack Compose + modular Gradle | WebView-first; Python agent SDKs in APK | Existing `SKILL.md:30-55` and UI/UX pack establish native Compose; agent pack explicitly says server-side only (`references/agent-intelligence/README.md:39-43`). |
| D-02 | Identity owner | One OIDC provider; Android public client uses authorization code + S256 PKCE | Two IdPs; direct grants; embedding client secrets | Backend ground rules `SKILL.md:89-93`; Keycloak runtime evidence and limitations require production hardening; public-client secrets are not valid. |
| D-03 | API boundary | Versioned REST/OpenAPI unless a measured GraphQL need exists | Unbounded GraphQL; ad-hoc JSON; direct database access | Backend eval BE-008/BE-011 and `references/backend/01-service-architecture.md` onward provide versioning/idempotency/error contracts. |
| D-04 | Backend shape | Modular monolith first, with explicit seams for workers/events | Microservices by default; two BaaS systems | `SKILL.md:89-93`; composition matrix and backend blueprints reject unnecessary combinations. |
| D-05 | Android local data | Room/DataStore local source of truth plus repository sync; WorkManager for durable reconciliation | Network-only repository; bespoke foreground polling | Official offline-first guidance requires local reads and repository-mediated network sync: https://developer.android.com/topic/architecture/data-layer/offline-first |
| D-06 | AI placement | Provider SDKs, prompts with proprietary data, vector indexes, privileged tools, and credentials stay behind authenticated backend | Model calls from APK; universal multi-framework wrapper | `references/agent-intelligence/README.md:39-47`; `EVOLUTION.md:28-30`. |
| D-07 | AI orchestration | Choose the smallest provider set per capability; durable approval is a backend service contract | Installing LangGraph + Agno + OpenAI Agents for ordinary chat | Agent registry/evals select by capability and warn on overlap; local approval/SQLite are demo controls, not production authorization. |
| D-08 | Billing authority | Google Play Billing client is a purchase UI/receipt source; backend verifies and owns entitlement state | Client-only unlock flags; provider billing mixed with Play entitlement | Backend limitations explicitly mark billing out of scope; production SaaS requires replay-safe verification and revocation. |
| D-09 | Push/realtime | FCM for device notifications; authenticated WebSocket/SSE or backend event API for live data | Tenant data in unauthenticated notification payloads; query-string bearer tokens | Backend BE-009 requires authorization, reconnect snapshot+cursor, bounded consumers, and multi-replica fan-out. |
| D-10 | Performance proof | Baseline + startup profiles and Macrobenchmark on release-like builds | Claiming guidance as measured performance | Official profile guidance distinguishes unminified capture from obfuscated release: https://developer.android.com/topic/performance/baselineprofiles/overview |
| D-11 | Release/security | Latest required target/compile SDK, explicit exported components, cleartext disabled, minified release, SBOM/license report | Shipping debug libraries, stale target API, implicit exported state | Android Core App Quality and Play target requirements: https://developer.android.com/docs/quality-guidelines/core-app-quality and https://support.google.com/googleplay/android-developer/answer/11926878?hl=en |
| D-12 | Observability | Correlation IDs, crash/ANR, metrics/traces, redaction, SLOs; AI traces exclude secrets/PII by policy | Raw prompt logging; client-only dashboards | Backend docs require request IDs/logs/metrics/traces/audit events; agent security requires trace redaction and hard budgets. |

## Open decisions requiring product input

1. Whether the first release is consumer subscription, B2B seat-based, or both; this changes Play Billing, invoicing, tax, and tenant entitlement modeling.
2. Whether offline writes are required or only offline reads; do not invent conflict semantics before this is decided.
3. Whether AI can perform side effects at all; default is read-only/reviewable tools until exact-action approval and durable audit are implemented.
4. Which jurisdictions and data classes apply; retention, deletion, regional storage, and consent vary by deployment.
5. Which form factors are in the launch contract; phone-only is a materially smaller acceptance surface than tablet/foldable/TV/Wear/XR.
