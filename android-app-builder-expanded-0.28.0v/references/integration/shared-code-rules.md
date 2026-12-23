# Shared-Code Rules

## May be shared (with contract + D-04 vectors)
Domain models & validation · API clients & error decoding · sync/conflict policy (H-04) ·
feature-flag evaluation inputs (G-02 registry) · analytics event taxonomy (G-01) ·
formatting/localisation primitives · crypto *policy* (algorithms/parameters, not key custody).

## Must stay native (adapters only)
Permissions & consent prompts · signing & provisioning · secure-storage custody (E-06 mechanisms) ·
lifecycle/background execution · notifications registration (G-03 platform halves) ·
platform UI & accessibility rendering · store billing SDK calls (entitlement *checking* may consume shared DTOs).

Enforcement: B-05 boundary checker (shared→platform = BLOCKED), H-01 parity checker,
E-06 validator (secret in plain storage = BLOCKED), H-03 (shell credential leakage = BLOCKED).
