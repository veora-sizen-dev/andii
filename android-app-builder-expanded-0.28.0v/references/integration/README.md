# Integration — how stacks combine (0.24.0)

Read in order: decision-matrix → interop-contracts → shared-code-rules → consistency →
compatibility-matrix.json. Dependency map: `references/skill-dependency-map.json` (0.23 skills)
extended by `references/integration/dependency-map.json` (framework/language layer).

Selection procedure (normative):
1. Score with A-02 (team skills, UI fidelity, sharing target, performance, native access, time, cost).
2. Load winning framework module(s) from `references/frameworks/`.
3. Freeze contracts with B-01/B-06/B-07; generate clients with C-03.
4. Gate parity with H-01; gate release with E9/E10/E11 evidence chain.
