# Failure modes, recovery, and versioning

## Failure-mode table

| Failure | User-visible behavior | Server action | Recovery / evidence |
|---|---|---|---|
| expired token | re-auth prompt; preserve draft locally | return 401 with request ID; do not retry blindly | refresh once, then sign-in |
| duplicate write / timeout | show accepted or already-submitted state | idempotency store returns original result | replay same key; never create a second message |
| entitlement unavailable | conservative deny for costly action; read-only access where safe | use last-known bounded projection only if policy permits; emit alert | reconcile billing webhook/catalog |
| provider timeout | message remains processing with retry affordance | bounded retry with same execution key; then dead-letter | operator replay after policy check |
| provider refusal/safety block | explain safe refusal; no raw provider details | persist classified outcome, redact prompt/tool data | evaluate policy/model route; no infinite retry |
| tool approval expired | ask for a fresh approval | do not execute stale approval | audit expiry and request new approval |
| broker unavailable | API accepts only if outbox commit succeeds; otherwise 503/202 | transactional outbox, backoff, alert | drain outbox; monitor lag |
| object scan pending/quarantined | file unavailable with status | block retrieval/tool access | scan callback or support review |
| worker crash / lease loss | progress may pause; client can reconnect | lease timeout; idempotent retry | attempt counter and DLQ |
| region failover | stale/read-only state may be shown | explicit failover mode; stop conflicting writes | reconcile sequence, ledger and events |
| deletion partial | account shows deletion in progress | domain jobs + acknowledgements | retry, escalate after deadline; retain audit minimum |

## Retry rules

Retry only transient failures, with exponential backoff, jitter, deadline and an idempotent operation key. Never retry authorization, validation, policy refusal, payment rejection or a tool side effect without a provider-specific idempotency contract. At-least-once events require deduplication by event ID and consumer checkpointing.

## Compatibility

- HTTP paths are versioned at `/v1`; additive optional response fields are backward-compatible. Breaking changes require `/v2` or negotiated media type.
- Event type names are stable; `schemaVersion` increments for incompatible payload changes. Consumers must tolerate unknown fields and ignore unknown event types safely.
- Android uses capability discovery and minimum-supported API versions, not build-number guesses. The server may disable capabilities by entitlement, region, rollout or incident flag.
- Database migrations are expand → backfill → dual-read/write if needed → contract switch → contract cleanup. Never deploy a writer that requires a field before all readers tolerate it.
- ADRs and published prompt/tool versions are immutable; supersede rather than rewrite.

## SLO-oriented guardrails

Track API availability, p95 accepted-message latency, execution completion rate, provider error rate, queue age, outbox lag, entitlement freshness, ledger reconciliation delta, deletion completion age and audit write failures. Alerts must name owner, runbook, severity and safe degradation.
