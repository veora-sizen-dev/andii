# Provider adapter records and native examples

`../registry.json` is the versioned capability registry. A record conforms to [`adapter-record.schema.json`](adapter-record.schema.json) and includes the reviewed release, license, host runtime, direct pinned install requirements, environment-variable names (never secret values), detection markers, capabilities, runnable example path, per-provider report, verified API surfaces, limitations, upstream citations and evidence date.

The record is an **adapter/selection interface**, not a common execution API. The generator selects dependencies and copies the chosen SDK-native example; it never wraps providers behind a fabricated `run()` call. The common output boundary is a reviewed project manifest plus a versioned backend/API contract—not a framework call wrapper.

| Provider | Owned capability surface | Native implementation | Report |
|---|---|---|---|
| `langgraph` | Stateful graph, checkpoint/resume, approval interrupt | LangGraph graph/checkpointer | [LangGraph](langgraph.md) |
| `agno` | Teams, tools, delegation, persisted workflow run records | Agno Agent/Team/Workflow APIs | [Agno](agno.md) |
| `llama_index` | Readers/parsing, indexes, retrieval/RAG | LlamaIndex ingestion/index/query APIs | [LlamaIndex](llama_index.md) |
| `litellm` | Model routing, fallbacks, spend/usage policy | LiteLLM Router/proxy config | [LiteLLM](litellm.md) |
| `langfuse` | Traces, evaluation and diagnostics | Langfuse SDK client/observations | [Langfuse](langfuse.md) |
| `openai_agents` | Handoffs, guardrails, sessions, tools | OpenAI Agents SDK Runner/Agent APIs | [OpenAI Agents SDK](openai_agents.md) |

Use the example as a minimal integration recipe, not as a production service. Review the selected provider report and official docs before upgrades. Dependencies are not installed by the skill generator. A provider key is read from the environment/secret manager at the server boundary; none is placed in an Android client, generated source or test fixture.
