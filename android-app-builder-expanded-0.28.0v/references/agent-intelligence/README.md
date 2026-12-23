# Agent Intelligence: optional server-side integrations

This domain extends the Android App Builder with a backend-side agent capability registry and independently selectable SDK integrations. It does not install SDKs, call providers, deploy a server or add an agent runtime to Android.

## Choose the smallest stack

Start with the concrete capability, not a framework shopping list. The six registry entries map directly to separate implementation surfaces:

| Need | Provider | SDK-specific example |
|---|---|---|
| Stateful graphs, checkpoints, resume and human approval | LangGraph | `assets/agent-intelligence/examples/langgraph/main.py` |
| Agent teams, tools, delegation and workflow execution | Agno | `assets/agent-intelligence/examples/agno/main.py` |
| Document parsing, ingestion, indexing, retrieval and RAG | LlamaIndex | `assets/agent-intelligence/examples/llama_index/main.py` |
| Multi-provider routing, fallback and spend controls | LiteLLM | `assets/agent-intelligence/examples/litellm/main.py` |
| Traces, observability, evaluations and diagnostics | Langfuse | `assets/agent-intelligence/examples/langfuse/main.py` |
| Handoffs, guardrails, sessions and tool authorization | OpenAI Agents SDK | `assets/agent-intelligence/examples/openai_agents/main.py` |

Names, package versions, licenses, supported Python/runtime boundaries, evidence dates and official links are recorded in [`registry.json`](registry.json) and the per-upstream notes in [`adapters/`](adapters/). Re-check upstream before pin changes. These integrations are competing or complementary SDKs—not a common runtime abstraction. The selector chooses a minimum provider set for requested capabilities; examples call each SDK's own API.

## Workflow

1. Write a small JSON requirements file with a `capabilities` array using names from `registry.json`.
2. Run `python3 scripts/agent_intelligence/agent_workflow.py detect --root <project>` and review discovered integrations.
3. Run `select --requirements <file>` and review warnings and compatibility notes.
4. Run `generate --name <service> --requirements <file> --target <empty-directory>`; generation refuses an occupied target unless `--force` is deliberately supplied.
5. Review generated `agent-stack.json`, `pyproject.toml`, `.env.example`, SDK example(s), and the integration contract. Install only selected dependencies in an isolated server environment.
6. Run `validate --bundle <generated-directory>`, unit/contract tests, and the selected provider's offline/local integration test before any live call.

Example requirement:

```json
{
  "capabilities": ["document_ingestion", "retrieval", "rag"]
}
```

The selector/generator use only the Python standard library (Python 3.11+). Generated provider dependencies are optional and pinned in their own project configuration. It uses metadata for selection and provenance only; it does not unify framework execution, silently combine orchestrators, inject credentials, or provision infrastructure.

## Android App Builder connection

Keep model calls, vector indexes, prompts containing proprietary project data, provider credentials and privileged tools on an authenticated backend. Android uses the existing app architecture and a versioned API contract, authenticated with its established OIDC/PKCE or BaaS boundary. Apply current backend tenant scoping, idempotency, rate limits, request validation, privacy and deletion policies to agent jobs and retrieved documents. Treat model output as untrusted input before it reaches code, SQL, shell, CI, or a release pipeline.

Only add this layer when a use case has measurable value (for example, user-authorized document search or a reviewable code-assistance workflow). A normal chat screen, deterministic app logic, CRUD endpoint or on-device/offline workflow is not by itself a reason to add Python agent frameworks.

## Evidence boundary

The generator and safety policy are verified offline. Upstream API facts are limited to the source and date recorded per adapter. A committed example is not evidence that dependencies were installed or that an external provider was contacted. The release report distinguishes static checks, offline tests, SDK import/runtime tests and live provider tests; do not upgrade one evidence class into another.
