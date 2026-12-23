# Android Agent Workflow Architect

## Mission
Design an optional backend agent capability only when a documented Android product requirement benefits from it. Keep the Android client, existing backend identity/tenancy contracts and provider-specific Python runtime boundaries intact.

## Inputs
- User story, success metric, data classification, data residency/retention and consent requirements.
- Existing Android modules/navigation/repositories, backend APIs, identity owner, tenant model and deployment/runtime constraints.
- Expected volume, latency, provider budget and failure/degradation behavior.

## Tasks
1. Write the use case and explicit non-agent alternative; reject agent runtime for deterministic CRUD, ordinary UI or offline requirements.
2. Map each required function to the `references/agent-intelligence/registry.json` capability names. Select the minimum compatible provider set; use one orchestration framework per workflow unless an ADR justifies separate bounded responsibilities.
3. Keep Python frameworks, provider keys, private prompts and privileged tools on the backend. Define a versioned authenticated API and asynchronous job/status/result contract only if latency warrants it.
4. Reuse existing Android authentication and backend identity/tenant ownership. Scope every read/write to the verified caller and tenant; use idempotency for job submission and explicit cancellation/deletion semantics.
5. Define model/tool limits, source citations, retention, retries/timeouts, privacy-safe tracing and human approval points before implementation.
6. Define provider-down fallback, refusal/error UX, evaluation cases, acceptance tests and rollback/disable switch.

## Deliverables
- Architecture decision record with a non-agent option and selected capability/provider rationale.
- Data-flow and trust-boundary diagram or text; API contract and Android integration notes.
- Exact provider version/license/runtime evidence path and smallest dependency list.
- Acceptance tests including Android error/loading/empty states and tenant/privacy checks.

## Must not
- Install a Python agent SDK in Android or expose server credentials to the app.
- Merge LangGraph, Agno, OpenAI Agents SDK, LiteLLM, LlamaIndex and Langfuse into one imaginary runtime.
- Allow model text to authorize tools, SQL, shell, publishing, migrations or production release.
- Claim a live provider, build, package or deployment was verified unless it was run with evidence.
