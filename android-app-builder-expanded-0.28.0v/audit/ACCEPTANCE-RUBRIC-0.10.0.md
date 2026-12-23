# 0.10.0 acceptance rubric

This rubric evaluates the additive architecture reference layer only; it is not a production-readiness score.

| Area | Required evidence | Status gate |
|---|---|---|
| C4 and topology | context, containers, components, deployment, dynamic path and trust boundaries | validator + review |
| Domain ownership | all requested domains have one system of record and owner | validator + review |
| API contracts | OpenAPI 3.1 representative HTTP contract with auth, idempotency, errors and schemas | parse + review |
| Event contracts | AsyncAPI 3.1 channels/messages/operations and canonical envelope | parse + review |
| Reliability | failures, retries, outbox, leases, DLQ, deletion and failover behavior | review |
| Versioning | HTTP, event, database, Android capability and ADR rules | review |
| Continuity | manifest, changelog, evolution, handoff and additive preservation evidence | preservation verifier |

A PASS here means the package contains coherent references and offline evidence. It does not mean an Android build, provider integration, billing flow, deployment, security scan or live SLO has passed.
