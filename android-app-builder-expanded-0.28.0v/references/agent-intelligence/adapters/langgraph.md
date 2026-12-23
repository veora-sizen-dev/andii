# LangGraph adapter

## Reviewed facts (2026-12-12)

Published release `langgraph==1.3.3`, MIT, Python `>=3.11,<4.0`. The registry installs only core LangGraph for the interrupt/checkpoint example; provider integrations are additional only when a model node is introduced. Native surfaces verified in upstream docs include `StateGraph`, `START`/`END`, `compile`, `invoke`, checkpoint configuration, `interrupt` and `Command(resume=...)`. See [graph API](https://docs.langchain.com/oss/python/langgraph/graph-api.md), [persistence](https://docs.langchain.com/oss/python/langgraph/persistence.md), and [quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart.md).

`examples/langgraph/main.py` uses `InMemorySaver` solely for an executable one-process demonstration. It pauses before a dry-run action and requires an approval identifier identical to the pending action ID. In-memory state is lost on restart. Use a supported durable checkpointer and authenticated resume endpoint for production; scope checkpoint access by tenant/user and configure server auth separately. Agent Server standalone guidance warns API auth is not enabled by default. Do not infer database durability or production approval UX from this example.

Sources: [release](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3), [PyPI metadata](https://pypi.org/pypi/langgraph/json), [custom auth](https://docs.langchain.com/langsmith/custom-auth.md), [standalone deployment](https://docs.langchain.com/langsmith/deploy-standalone-server.md), [versioning](https://docs.langchain.com/oss/python/versioning.md).
