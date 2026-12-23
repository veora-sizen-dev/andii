# Canva connector profile

Use official Canva MCP/REST documentation already recorded in the research report. Request individual end-user authorization, exact scopes, workspace binding and provider-supported operations only. Store connection references in a secure backend vault; never write raw tokens to this package, mobile code, logs or `.mcp.json`.

Health check: provider-defined authenticated metadata request. Timeout, retry, rate limits, retention, disconnect and scope behavior must be recorded from the target connector before enabling it. Manual fallback: user performs the design operation in Canva and supplies an exported artifact or public design URL; do not impersonate Canva or claim automated export.

Status of live Canva execution in this package: UNVERIFIED.
