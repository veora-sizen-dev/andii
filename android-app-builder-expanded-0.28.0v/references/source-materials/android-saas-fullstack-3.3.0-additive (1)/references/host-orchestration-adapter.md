# Host orchestration adapter

The package-native coordinator is optional and must be discovered on the active host. Do not infer that `orchestration_start`, `orchestration_next`, `orchestration_submit`, or `orchestration_status` exist merely because this package describes them. If those tools are absent, record the coordinator as unavailable and use a host-native subagent/workflow facility only when its live contract is inspected and its role reports are retained.

The six intended roles are `architect`, `capability_discovery`, `developer`, `auditor`, `evaluator`, and `release_manager`. Role issuance is not role execution: retain the role input, output, evidence, and gate decision. A missing role report blocks release. Parent-only tools cannot be delegated to subagents.

Never use this adapter to install a component, connect an account, read credentials, widen permissions, publish, deploy, or bypass a failed gate. Those actions require their own exact approval and live evidence.
