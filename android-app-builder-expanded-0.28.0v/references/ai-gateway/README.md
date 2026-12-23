# Production AI Gateway Blueprint (optional)

**Status:** architecture blueprint, not a deployed gateway or ready-made production service. It adds a provider-neutral contract around the existing server-side AI integration domain; adopting it does not require changing Android, replacing any existing adapter, or adding a runtime dependency.

## Situation and intended boundary

The package already contains six separate optional integrations: LangGraph, Agno, LlamaIndex, LiteLLM, Langfuse and OpenAI Agents SDK. They are not a shared runtime. This blueprint fills the missing server application boundary for model calls and operational controls; it does not collapse or replace those adapters.

**Trust boundary:** Android authenticates to the app's versioned API and calls only that API. The authenticated application backend authorizes the tenant/user, resolves an allowlisted logical model and prompt version, reserves quota/spend, invokes a provider adapter (optionally the existing LiteLLM integration), normalizes results and writes the usage ledger. Provider keys, LiteLLM master/virtual keys, privileged tools and provider endpoints are backend-only. Android never selects arbitrary upstream URLs, credentials, provider model IDs, or privileged call options.

```text
Android app --OIDC/session token--> App API / AI application service
                                      | authz + tenant + allowlists
                                      | atomic quota/spend reservation
                                      | prompt/model/capability policy
                                      v
                               Provider-neutral port
                                  /            \
                    existing LiteLLM        preserved adapters
                    adapter/Router/Proxy       (unchanged)
                                  \            /
                                providers
                                      |
                         normalized usage ledger
```

The logical gateway is an application-service boundary, not a mandate for a second network gateway or a new orchestration framework. An existing LiteLLM SDK Router may implement the port when its model/provider coverage fits. An already deployed LiteLLM Proxy may supply its own configured virtual-key and spend controls. Do not deploy the Proxy just to implement this document; the SDK Router alone does not imply shared, durable, hard spend enforcement. Langfuse or other telemetry can be separately and optionally attached; never make telemetry a required inference hop.

## Provider-neutral request/response contracts

Machine-readable schemas are in `contracts/`. The canonical call is `POST /v1/ai/responses` with the authenticated app session, `X-Request-Id` (server validates or generates), and `Idempotency-Key` for retry-safe create operations. A caller supplies a logical `task`, typed `input`, an optional capability requirement set, and a bounded output token ceiling. They do not supply provider credentials or a raw upstream model name. Server policy chooses prompt and model versions. The non-stream result is a normalized response or normalized error with request ID.

A streaming request returns `text/event-stream` events: `response.started`, ordered `response.delta`, optional `response.usage`, and exactly one terminal `response.completed`, `response.failed`, or `response.cancelled`. Events include request ID, sequence, and stable event ID. Comments/heartbeats are not contract events. Clients must treat deltas as provisional until a terminal success; provider failure after visible output is not transparently replayed to another provider. `DELETE /v1/ai/requests/{request_id}` requests cancellation. Closing the SSE connection also signals cancellation where supported. Cancellation is best effort: acknowledge only the app-side state transition and distinguish it from confirmation that an upstream provider stopped work. Do not claim universal upstream cancellation across LiteLLM SDK, Proxy, streaming modes, or providers.

Errors use stable app-owned codes and never proxy raw provider messages, headers, URLs, or stack traces. Provider/model details may be exposed only when explicitly approved as non-sensitive diagnostics. `request_id` is always present. The API returns backpressure, quota, timeout and cancellation status with consistent status mapping documented in the schema notes.

## Request lifecycle and production controls

1. **Authenticate and authorize:** resolve principal and tenant from verified server-side identity; deny absent or invalid context. Enforce user, tenant, feature, resource, and data-residency policy before provider dispatch. Android's request body is untrusted.
2. **Validate and redact:** validate payload size, role/content shape, supported modalities, requested output ceiling, and allowed task. Redact/separate secrets and personal data before telemetry; apply any prompt redaction only under a documented product policy, preserving inference semantics explicitly. Never log raw prompt/response by default. Do not rely on observability vendor omission headers to prevent transmission.
3. **Select prompt and model:** resolve an immutable prompt identifier + version and a server-owned logical model alias. Route against a capability manifest (context window, modalities, structured output/tool support, streaming, residency, latency class, approved data classification, cost class). Reject if no allowed route meets mandatory constraints; do not silently degrade capability or move data across residency/classification boundaries.
4. **Preflight and reserve:** enforce per-principal, per-tenant, per-model and global concurrent-request/rate limits; reserve input estimate + maximum output + all allowed fallback attempt exposure atomically against tenant token and monetary ceilings. Include price uncertainty/margins and reserve at the maximum of all possible attempt costs, not merely expected primary cost. If price/capability is unknown, reject or route only to a known-priced allowed model. A hard cap requires a transactional shared ledger or authoritative provider/proxy hard limit; an in-process counter or stale LiteLLM cost map is not a hard ceiling. Reservation is held until finalization/reconciliation and released or adjusted according to durable state.
5. **Dispatch once through the provider-neutral port:** set one end-to-end deadline, per-attempt timeout, cancellation token, maximum provider attempts, and a bounded retry/fallback policy. Choose exactly one layer to own retries (gateway policy OR LiteLLM Router), with all lower-level provider SDK retries disabled or included in the same explicit attempt budget. Propagate the same request/correlation ID and a safe, bounded idempotency key where provider semantics support it.
6. **Normalize and account:** translate provider output/errors into the app contract, record input/output/cached token counts and units when available, model alias and resolved provider/model, prompt version, attempt count, estimated/final cost and currency, reservation result, latency, finish reason, and usage provenance. Missing or estimated usage is marked as such, never represented as exact. Append an immutable usage-ledger event and reconcile provider invoices/pricing later; the event is not the billing system of record unless that is explicitly designed and audited.
7. **Finalize:** commit/refund reservation transactionally/idempotently, emit operational metrics, and apply retention/deletion controls. Telemetry failure must not corrupt the usage ledger or cause an uncontrolled provider retry. Critical policy/ledger failure is fail-closed before dispatch; post-dispatch accounting failure is durably queued and alerts rather than silently dropping the event.

## Timeout, retry, fallback and outage policy

Use one absolute request deadline that includes queueing, routing and provider latency. Each attempt timeout is no longer than the remaining deadline; enforce a bounded connect/read timeout and an output-token ceiling. A retry is allowed only for a classified transient failure (e.g. connection establishment, 429/selected 5xx) before any response content is committed, and only if the remaining deadline and reserved budget suffice. Respect `Retry-After` only when bounded by remaining deadline. Do not retry validation/authz/quota/content-policy errors, unknown failures, or client cancellation. No unbounded exponential retry.

Fallback must be an explicit ordered, finite list (default: one alternate), selected only for configured transient/provider-outage failure classes and only when the alternate passes the same capability, tenant, residency, data-classification, allowlist, price, and budget checks. Never fallback on policy denial. Never use a lower-capability model unless the task declares that downgrade acceptable and records it. Streaming fallback ends once user-visible content has been emitted; before first content, fallback remains subject to the same single attempt budget.

Track per-deployment health/cooldown/circuit state centrally or in the selected LiteLLM Router where that runtime is already used. On provider outage, shed low-priority traffic, reject quickly with a stable retryable error and retry hint, keep unaffected providers/tasks available, and expose no raw upstream diagnostics. A half-open probe must be separately bounded. Do not let automatic model fallback cross data policy or hard spend ceilings.

## Idempotency and cancellation

Require an idempotency key for response creation where a client/network retry could duplicate a billable request. Scope uniqueness to tenant + authenticated principal + endpoint, store a canonical request hash and state/result reference, reject reuse with a different hash, and define TTL/retention. A repeated in-progress call returns the same operation/request reference; a completed call may replay only its authorized stored response within retention policy. This does not promise exactly-once provider execution: ambiguous timeout after provider acceptance requires reconciliation and must not trigger a second uncapped charge. Propagate provider-side idempotency only where that provider explicitly supports the semantics. Cancellation races are resolved by durable state transitions; completed is not overwritten by cancelled.

## Usage ledger event

`contracts/usage-ledger-event.schema.json` defines an append-only event shape with unique `event_id`, `request_id`, tenant/principal pseudonyms, logical task/model alias, provider/model when allowed, prompt ID/version, token units and provenance, cost estimate/finalization status, currency, attempts/fallbacks, timestamps and policy decision. Do not include prompts, completions, API keys, authorization tokens, provider request headers, or raw provider error payloads. Apply tenant access controls, encryption, retention and audit policy. Ledger writes and reservation finalization must be idempotent under an event ID; deduplicate delivery and version the schema additively.

## LiteLLM fit and API pin discipline

The existing adapter note/example already pins `litellm==1.113.2` and demonstrates `Router`, deployment `model_name`, a single configured fallback, `acompletion()`, timeout/output cap, and a local estimated reservation. This blueprint does not change that pin or claim that a local estimate is hard billing protection. Official LiteLLM documentation reviewed 2026-12-12 distinguishes SDK Router routing/retry/fallback/cooldown from Proxy virtual keys, database-backed budgets and spend policies; use the Proxy only when separately selected, configured, protected and tested. Router retry, timeout, cooldown, streaming and cancellation behavior is version/configuration/provider-specific. Recheck the exact locked source/runtime and test against it before adopting any exact method, parameter, or operational promise.

Provider adapters map the canonical request to each provider's supported subset and normalize output/usage/errors. A capability registry is data/config, not inference from provider name; assert exact model capabilities and provider parameters. Keep six existing agent adapters and their APIs unchanged. Add no Portkey or Helicone gateway; their reviewed projects inform patterns only. Helicone can be an optional telemetry sink only after a data-flow/privacy review; its docs distinguish proxy forwarding from out-of-band logging and warn that omit-content headers may still send content to its backend.

## Verification plan and offline contract tests

Run from the package root:

```bash
python3 -m unittest discover -s tests/ai_gateway -v
python3 scripts/ai_gateway/validate_blueprint.py
```

The tests validate schemas and deterministic policy helpers without network access, credentials, package installs, or a live provider. Contract/provider integration tests to implement in the consuming backend must cover:

- Valid normalized response, usage marked reported/estimated/missing, stable error envelope, request ID, and OpenAPI/schema compatibility.
- SSE ordering, terminal-event uniqueness, disconnect/cancel race, cancellation after completion, and no cross-provider replay after a visible delta.
- Authenticated tenant isolation, deny-by-default model/task/prompt allowlists, capability filtering, residency/data-classification routing, and no provider secret in Android config or response.
- Concurrent atomic token/spend reservation, tenant hard ceilings, unknown pricing rejection, fallback-reservation coverage, idempotent finalization, duplicate event delivery, ledger outage fail-closed before dispatch, post-dispatch reconciliation alerting.
- Idempotency same-hash replay, hash conflict, in-progress duplicates, expiration, and ambiguous upstream timeout behavior.
- Retry classification, maximum attempts/deadline, retry-after bounds, fallback denial on policy/quota errors, circuit open/half-open, outage isolation, streaming no-replay after first delta.
- Redaction, prompt/response omission, logging failure isolation, request ID propagation, safe diagnostics, rate/concurrency caps, and ledger retention/deletion.
- Provider adapter contract tests against fakes and separately against the exact locked LiteLLM version/provider sandbox; do not call providers in offline tests.

The blueprint is not evidence that a backend endpoint, transactional ledger, quota enforcement, streaming cancellation, provider parity, or deployment exists. Those claims require implementation and integration/operational evidence.
