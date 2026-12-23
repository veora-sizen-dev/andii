# LiteLLM adapter

## Reviewed facts (2026-12-12)

Published PyPI and git tag observed at `litellm==1.113.2`, MIT outside the separately licensed enterprise subtree, Python `>=3.10,<3.16`. The GitHub `releases/latest` endpoint lagged at v1.113.0; this registry follows the concrete PyPI/tag artifact and documents the discrepancy. Upstream also offers `litellm-core` as a lean SDK alternative; it overlaps and must not be co-installed with `litellm`.

The example uses the native Python `Router`, deployment `model_name`, `fallbacks`, and `acompletion()` API. It permits one primary request and a single configured backup, with retries disabled, timeouts, output cap, and local estimated reservation. The cost estimate is not a hard billing guarantee. LiteLLM Proxy virtual keys, team budgets and spend policies require the proxy, correct database/configuration and provider-side limits. The SDK-only example does not provision those controls.

Keep master/provider keys in server secrets. If Android calls a gateway, authenticate it with tenant-scoped virtual credentials and rate limits; never ship upstream keys. Reconcile reported usage/pricing against provider invoices.

Sources: [PyPI 1.113.2](https://pypi.org/project/litellm/1.113.2/), [PyPI JSON](https://pypi.org/pypi/litellm/json), [tag list](https://api.github.com/repos/BerriAI/litellm/tags?per_page=20), [latest release endpoint](https://api.github.com/repos/BerriAI/litellm/releases/latest), [SDK](https://docs.litellm.ai/docs/python_sdk), [Router](https://docs.litellm.ai/docs/routing), [virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys), [security](https://docs.litellm.ai/docs/proxy/security_best_practices).
