# Capability evidence registry

Record runtime capabilities as observations, not assumptions. Keep `availability`, `auth_state`, `permission`, and `callability` separate. Valid availability values are `available`, `installed_not_connected`, `discovered_not_installed`, `unavailable`, and `unknown`; valid auth values are `not_required`, `connected`, `disconnected`, and `unknown`; permission is `read`, `write`, or `admin`; callability is `callable`, `not_callable`, or `unknown`.

For each record include provider, kind, surface, canonical capability IDs, side effect, evidence source, observation time, constraints, and whether the result was planned, invoked, succeeded, failed, or unverified. Never place API keys, tokens, cookies, passwords, or raw OAuth material in the registry. A server-level `auth: not_applicable` observation does not prove that a user connector is authenticated or authorized.

Use `03-capability-inventory.json` from the GFCEDIP cycle artifacts as the evidence format for this release; refresh it immediately before any state-changing execution.
