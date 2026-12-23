# Skill Dependency Map — 0.23.0v (49 skills)

Edges: `depends_on` = consumes another new skill's output; `integrates` = wraps/extends existing E1–E14 capability.

```mermaid
graph TD
    A01["A-01 product-brief-to-prd"]
    A02["A-02 platform-strategy-decider"]
    A03["A-03 roadmap-milestone-planner"]
    A04["A-04 requirements-traceability"]
    A05["A-05 risk-threat-modeler"]
    A06["A-06 estimation-scope-cutter"]
    B01["B-01 api-contract-first-designer"]
    B02["B-02 kmp-shared-module-scaffolder"]
    B03["B-03 ios-swiftui-module-scaffolder"]
    B04["B-04 android-feature-module-scaffolder"]
    B05["B-05 module-boundary-enforcer"]
    B06["B-06 data-model-sync-designer"]
    B07["B-07 auth-session-bridge"]
    C01["C-01 gradle-build-runner"]
    C02["C-02 xcode-build-runner"]
    C03["C-03 codegen-pipeline"]
    C04["C-04 artifact-packager"]
    C05["C-05 dependency-vulnerability-scanner"]
    C06["C-06 sdk-upgrade-migrator"]
    D01["D-01 android-test-runner"]
    D02["D-02 ios-test-runner"]
    D03["D-03 contract-test-runner"]
    D04["D-04 shared-test-vectors"]
    D05["D-05 snapshot-visual-regression"]
    D06["D-06 lint-format-gate"]
    D07["D-07 performance-benchmark-runner"]
    D08["D-08 coverage-quality-gate"]
    E01["E-01 mobile-hardening-checker"]
    E02["E-02 secrets-scanner"]
    E03["E-03 privacy-manifest-generator"]
    E04["E-04 sast-dast-orchestrator"]
    E05["E-05 passkey-biometric-flows"]
    E06["E-06 secure-storage-bridge"]
    E07["E-07 dependency-license-clearance"]
    F01["F-01 store-release-lanes"]
    F02["F-02 signing-key-manager"]
    F03["F-03 ci-pipeline-builder"]
    F04["F-04 backend-deploy-promoter"]
    F05["F-05 release-notes-changelog"]
    F06["F-06 rollout-experiment-manager"]
    G01["G-01 crash-analytics-instrumentation"]
    G02["G-02 feature-flag-client"]
    G03["G-03 push-notification-coordinator"]
    G04["G-04 observability-slo-alerts"]
    G05["G-05 ab-test-experimentation"]
    H01["H-01 platform-parity-checker"]
    H02["H-02 deep-link-universal-link"]
    H03["H-03 hybrid-web-shell-coordinator"]
    H04["H-04 offline-sync-conflict-coordinator"]
    A01 --> B02
    A01 -.-> E3
    A02 --> B02
    A02 --> B03
    A02 --> H03
    A02 -.-> E8
    A03 --> A01
    A03 --> A02
    A03 --> D08
    A03 --> F06
    A04 --> A01
    A04 --> D03
    A04 -.-> E9
    A05 --> E01
    A05 -.-> E3
    A06 --> A01
    A06 --> A03
    B01 --> C03
    B01 --> D03
    B01 -.-> E3
    B02 --> H01
    B02 -.-> E2
    B02 -.-> E8
    B03 --> D02
    B03 --> H01
    B03 -.-> E1
    B03 -.-> E8
    B04 -.-> E1
    B04 -.-> E2
    B05 --> B02
    B05 --> B03
    B05 --> B04
    B05 -.-> E1
    B05 -.-> E8
    B06 --> H04
    B06 -.-> E2
    B06 -.-> E3
    B06 -.-> E4
    B07 --> E05
    B07 --> E06
    B07 -.-> E2
    B07 -.-> E3
    C01 --> C04
    C01 -.-> E1
    C01 -.-> E9
    C02 --> B03
    C02 --> C04
    C02 -.-> E9
    C03 --> B01
    C03 --> B06
    C03 --> D03
    C03 -.-> E3
    C04 --> F02
    C04 -.-> E10
    C04 -.-> E11
    C04 -.-> E9
    C05 --> C06
    C05 -.-> E10
    C05 -.-> E11
    C06 --> C01
    C06 --> C02
    C06 -.-> E1
    D01 --> A04
    D01 --> C01
    D01 -.-> E1
    D02 --> A04
    D02 --> B03
    D02 --> C02
    D03 --> B01
    D03 --> C03
    D03 -.-> E14
    D03 -.-> E3
    D04 --> D01
    D04 --> D02
    D04 --> H01
    D04 -.-> E8
    D05 --> B03
    D05 --> B04
    D05 -.-> E1
    D06 --> C01
    D06 --> C02
    D06 --> F03
    D06 -.-> E3
    D07 --> C01
    D07 --> D02
    D07 -.-> E1
    D08 --> A03
    D08 --> D01
    D08 --> D02
    D08 --> F03
    E01 --> A05
    E01 -.-> E2
    E01 -.-> E3
    E01 -.-> E9
    E02 --> C04
    E02 --> F02
    E02 -.-> E11
    E03 --> C05
    E03 --> E01
    E03 --> F01
    E04 --> D06
    E04 -.-> E3
    E05 --> B07
    E05 --> E06
    E05 -.-> E3
    E06 --> B06
    E06 --> B07
    E06 -.-> E2
    E07 --> C05
    E07 -.-> E10
    F01 --> C04
    F01 --> E03
    F01 --> F02
    F01 -.-> E9
    F02 --> C04
    F02 --> E02
    F02 --> F01
    F02 -.-> E11
    F03 --> C01
    F03 --> C02
    F03 --> D01
    F03 --> D02
    F03 --> D06
    F03 --> D08
    F03 --> F01
    F03 -.-> E10
    F03 -.-> E11
    F03 -.-> E9
    F04 --> F03
    F04 -.-> E3
    F04 -.-> E4
    F05 --> A03
    F05 --> F01
    F06 --> F01
    F06 --> G01
    F06 --> G02
    F06 --> G04
    G01 --> A05
    G01 --> E03
    G01 --> G04
    G02 --> F06
    G02 --> G04
    G02 -.-> E3
    G02 -.-> E5
    G03 --> B01
    G03 --> G01
    G03 --> H02
    G04 --> F06
    G04 --> G01
    G04 --> G02
    G04 -.-> E3
    G04 -.-> E5
    G05 --> A01
    G05 --> G01
    G05 --> G02
    H01 --> B02
    H01 --> B03
    H01 --> B04
    H01 --> D04
    H01 -.-> E8
    H02 --> E01
    H02 --> G03
    H02 -.-> E2
    H03 --> B01
    H03 --> B03
    H03 --> B04
    H03 --> B07
    H03 --> H01
    H03 -.-> E8
    H04 --> B06
    H04 -.-> E2
    H04 -.-> E3
    H04 -.-> E4
```

| Skill | Depends on (new) | Integrates (existing) |
|---|---|---|
| A-01 `product-brief-to-prd` | B-02 | E3 |
| A-02 `platform-strategy-decider` | B-02, B-03, H-03 | E8 |
| A-03 `roadmap-milestone-planner` | A-01, A-02, D-08, F-06 | — |
| A-04 `requirements-traceability` | A-01, D-03 | E9 |
| A-05 `risk-threat-modeler` | E-01 | E3 |
| A-06 `estimation-scope-cutter` | A-01, A-03 | — |
| B-01 `api-contract-first-designer` | C-03, D-03 | E3 |
| B-02 `kmp-shared-module-scaffolder` | H-01 | E2, E8 |
| B-03 `ios-swiftui-module-scaffolder` | D-02, H-01 | E1, E8 |
| B-04 `android-feature-module-scaffolder` | — | E1, E2 |
| B-05 `module-boundary-enforcer` | B-02, B-03, B-04 | E1, E8 |
| B-06 `data-model-sync-designer` | H-04 | E2, E3, E4 |
| B-07 `auth-session-bridge` | E-05, E-06 | E2, E3 |
| C-01 `gradle-build-runner` | C-04 | E1, E9 |
| C-02 `xcode-build-runner` | B-03, C-04 | E9 |
| C-03 `codegen-pipeline` | B-01, B-06, D-03 | E3 |
| C-04 `artifact-packager` | F-02 | E10, E11, E9 |
| C-05 `dependency-vulnerability-scanner` | C-06 | E10, E11 |
| C-06 `sdk-upgrade-migrator` | C-01, C-02 | E1 |
| D-01 `android-test-runner` | A-04, C-01 | E1 |
| D-02 `ios-test-runner` | A-04, B-03, C-02 | — |
| D-03 `contract-test-runner` | B-01, C-03 | E14, E3 |
| D-04 `shared-test-vectors` | D-01, D-02, H-01 | E8 |
| D-05 `snapshot-visual-regression` | B-03, B-04 | E1 |
| D-06 `lint-format-gate` | C-01, C-02, F-03 | E3 |
| D-07 `performance-benchmark-runner` | C-01, D-02 | E1 |
| D-08 `coverage-quality-gate` | A-03, D-01, D-02, F-03 | — |
| E-01 `mobile-hardening-checker` | A-05 | E2, E3, E9 |
| E-02 `secrets-scanner` | C-04, F-02 | E11 |
| E-03 `privacy-manifest-generator` | C-05, E-01, F-01 | — |
| E-04 `sast-dast-orchestrator` | D-06 | E3 |
| E-05 `passkey-biometric-flows` | B-07, E-06 | E3 |
| E-06 `secure-storage-bridge` | B-06, B-07 | E2 |
| E-07 `dependency-license-clearance` | C-05 | E10 |
| F-01 `store-release-lanes` | C-04, E-03, F-02 | E9 |
| F-02 `signing-key-manager` | C-04, E-02, F-01 | E11 |
| F-03 `ci-pipeline-builder` | C-01, C-02, D-01, D-02, D-06, D-08, F-01 | E10, E11, E9 |
| F-04 `backend-deploy-promoter` | F-03 | E3, E4 |
| F-05 `release-notes-changelog` | A-03, F-01 | — |
| F-06 `rollout-experiment-manager` | F-01, G-01, G-02, G-04 | — |
| G-01 `crash-analytics-instrumentation` | A-05, E-03, G-04 | — |
| G-02 `feature-flag-client` | F-06, G-04 | E3, E5 |
| G-03 `push-notification-coordinator` | B-01, G-01, H-02 | — |
| G-04 `observability-slo-alerts` | F-06, G-01, G-02 | E3, E5 |
| G-05 `ab-test-experimentation` | A-01, G-01, G-02 | — |
| H-01 `platform-parity-checker` | B-02, B-03, B-04, D-04 | E8 |
| H-02 `deep-link-universal-link` | E-01, G-03 | E2 |
| H-03 `hybrid-web-shell-coordinator` | B-01, B-03, B-04, B-07, H-01 | E8 |
| H-04 `offline-sync-conflict-coordinator` | B-06 | E2, E3, E4 |
