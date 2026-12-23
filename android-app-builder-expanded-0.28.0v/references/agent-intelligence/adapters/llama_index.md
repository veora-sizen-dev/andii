# LlamaIndex adapter

## Reviewed facts (2026-12-12)

The umbrella PyPI release is `llama-index==0.14.26` (MIT, Python `>=3.11,<4.0`), but it is intentionally not installed. The example uses `llama-index-core==0.14.26`, `llama-index-llms-openai==0.9.1`, and `llama-index-embeddings-openai==0.8.0`; each integration is pinned independently. PyPI release metadata, not a newer main-branch version, is the compatibility source. The framework exposes ingestion/readers, document/node transformations, indexing/storage, retrievers/query engines, RAG, agents, and evaluation. This example intentionally accepts only bounded UTF-8 text and uses an ephemeral in-memory vector index.

The source tree's `SECURITY.md` describes the library as intended for trusted execution and puts URL/path/text validation, data-size limits, access control, rate limits and prompt-injection defense on the host application. Never ingest arbitrary URLs or tenant documents without authorization. For production use a persistent vector store with enforced tenant metadata filters, retention/deletion controls, and least-privilege retrieval. Embeddings and LLM calls may incur provider charges.

Sources: [repository](https://github.com/run-llama/llama_index), [PyPI core](https://pypi.org/project/llama-index-core/), [LLM integration metadata](https://pypi.org/pypi/llama-index-llms-openai/json), [embedding metadata](https://pypi.org/pypi/llama-index-embeddings-openai/json), [security](https://github.com/run-llama/llama_index/blob/main/SECURITY.md), [installation](https://developers.llamaindex.ai/python/framework/getting_started/installation/), [starter example](https://developers.llamaindex.ai/python/framework/getting_started/starter_example/).
