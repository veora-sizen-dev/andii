# Connector Availability — 0.16.0v

| Connector | State | Use / boundary |
|---|---|---|
| GitHub | enabled; authenticated; read-only API check passed | Identity check only; no repository modified; no secret stored |
| Google Gemini | catalogued; disabled | Logged; no API call or key requested |
| OpenRouter (MCP/API) | catalogued; disabled | Logged; no model call or key requested |
| GitHits | catalogued; disabled | Logged; no investigation call |
| Exa / Context7 | catalogued; disabled | Logged; no web call |
| Google Workspace | catalogued; disabled | Logged; not needed for local archive analysis |

The audit used local metadata and ZIP CRC checks only.
