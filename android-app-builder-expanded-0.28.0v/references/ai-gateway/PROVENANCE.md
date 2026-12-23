# Provenance — AI Gateway Blueprint (0.12.0)

Research performed 2026-12-12. The references below were consulted selectively as candidates; no candidate except existing LiteLLM knowledge is a package dependency. External documentation is mutable; the notes describe pages consulted on the stated date, not a guarantee of future API behavior.

## Sources and applied findings

| Source | Selectively verified | Applied / excluded |
|---|---|---|
| [LiteLLM docs](https://docs.litellm.ai/) | Router alias-to-deployment routing, retry/fallback/cooldown separation, timeout controls, streaming constraints, Proxy virtual keys and database-backed budgets, spend cost-map caveats, non-streaming Proxy `cancel_on_disconnect` behavior. | Applied: use existing LiteLLM selectively behind the app-owned provider-neutral port; retry ownership must be singular; hard spend must be app-ledger/provider/proxy enforced, not inferred from SDK estimates; cancellation is best effort, never universal. |
| [LiteLLM repository](https://github.com/BerriAI/litellm) | SDK/Router and separate Proxy deployment shapes; upstream README/docs; root license caveat for separately licensed enterprise subtree; production/security guidance. | Applied: no new Proxy deployment by implication; check exact locked source and specific license/deployment before adoption. Existing package adapter source, `references/agent-intelligence/adapters/litellm.md`, and `assets/agent-intelligence/examples/litellm/main.py` were inspected. Existing `litellm==1.113.2` selection and example were not modified. |
| [Portkey Gateway repository](https://github.com/Portkey-AI/gateway) | Unified request shape, configurable retries/fallback/load balancing/timeouts and request trace IDs; the repo documents a 2.0 pre-release. | Pattern evidence only for bounded resilience and correlation. Not adopted: additional gateway would duplicate boundary and increase operations/data-path scope. |
| [Helicone repository](https://github.com/Helicone/helicone) | Proxy and out-of-band logging designs, component/storage topology and maintained-but-not-actively-developed LiteLLM callback warning. | Pattern evidence only. No gateway or callback dependency added. Telemetry must be optional, redacted and privacy-reviewed. |
| [Helicone docs](https://docs.helicone.ai/) | Gateway forwarding vs async logging, request/session metadata, omit-request/response headers, and warning that omit headers still send data to Helicone; distinct async no-content controls. | Applied: request IDs and privacy controls are app-owned; omit header is not an exfiltration-prevention control; async telemetry may reduce critical-path coupling but remains a data processor requiring review. |

## Source URLs inspected

- LiteLLM Router and reliability: https://docs.litellm.ai/docs/router/learn/concepts ; https://docs.litellm.ai/docs/router/learn/reliability ; https://docs.litellm.ai/docs/routing
- LiteLLM timeout, config, virtual keys, spend: https://docs.litellm.ai/docs/proxy/timeout ; https://docs.litellm.ai/docs/proxy/config_settings ; https://docs.litellm.ai/docs/proxy/virtual_keys ; https://docs.litellm.ai/docs/proxy/cost_tracking
- LiteLLM implementation/security: https://docs.litellm.ai/docs/completion/input ; https://docs.litellm.ai/docs/proxy/prod ; https://docs.litellm.ai/docs/proxy/security_best_practices ; https://github.com/BerriAI/litellm/blob/main/LICENSE
- Portkey patterns: https://raw.githubusercontent.com/Portkey-AI/gateway/main/README.md ; https://raw.githubusercontent.com/Portkey-AI/gateway/main/cookbook/getting-started/automatic-retries-on-failures.md ; https://raw.githubusercontent.com/Portkey-AI/gateway/main/cookbook/getting-started/resilient-loadbalancing-with-failure-mitigating-fallbacks.md
- Helicone implementation/docs: https://github.com/Helicone/helicone ; https://docs.helicone.ai/references/proxy-vs-async.md ; https://docs.helicone.ai/helicone-headers/header-directory.md ; https://docs.helicone.ai/references/data-autonomy.md ; https://docs.helicone.ai/getting-started/integration-method/litellm.md ; https://docs.helicone.ai/features/advanced-usage/omit-logs

## Evidence limits

- Source review is selective. No source was exhaustively audited, no live gateway deployed, and no production system or provider was called.
- LiteLLM docs are current at observation time but do not specify this application's dependency lock/runtime compatibility. The existing adapter's recorded 1.113.2 pin is not a new recommendation or proof of operational compatibility.
- Router/Proxy features vary by version, configuration, deployment, provider and call type. Specifically, Proxy `cancel_on_disconnect` documentation does not prove direct SDK, streaming, or universal provider cancellation.
- Spend/cost maps are not invoice truth. Hard caps require a durable atomic reservation/enforcement point, known upper bounds and invoice reconciliation/provider-side controls.
- Portkey and Helicone were candidates and research references only. No APIs from them are included in the new schemas; no second gateway or telemetry vendor is required.
- The schemas and example policy are original project blueprints, not copied upstream implementation code. `example.invalid` schema IDs intentionally indicate local design-time artifacts, not published URLs.
