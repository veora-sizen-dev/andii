# Langfuse adapter

## Reviewed facts (2026-12-12)

The selected Python SDK is `langfuse==5.3.0`, MIT, Python `>=3.11,<4.0`; SDK v5 requires Langfuse server >=4.59.0. A server release observed at v4.94.0 is a separate version stream. The example uses `get_client()`, `start_as_current_observation(as_type="span"/"generation")`, `update()` and `flush()` with synthetic data and no provider call. Current SDK v5 is OTel-based; OTLP/HTTP is documented, while OTLP gRPC is not supported. This is a backend SDK, not an Android SDK.

Observations may contain prompts, outputs, metadata and tool arguments. Apply masking/redaction, retention and access controls; never place the secret key in Android or a browser. Instrument the authenticated backend. Langfuse Cloud pricing and quotas are time-sensitive and must be rechecked when setting production limits. Self-hosted monorepo enterprise-specific paths have separate licensing; the Python SDK remains MIT.

Sources: [server v4.94.0](https://github.com/langfuse/langfuse/releases/tag/v4.94.0), [Python SDK v5.3.0](https://github.com/langfuse/langfuse-python/releases/tag/v5.3.0), [PyPI](https://pypi.org/project/langfuse/), [compatibility](https://langfuse.com/docs/compatibility), [Python SDK docs](https://langfuse.com/docs/observability/sdk/python/overview), [security](https://langfuse.com/security), [masking](https://langfuse.com/docs/observability/features/masking), [pricing](https://langfuse.com/pricing), [limits](https://langfuse.com/faq/all/api-limits).
