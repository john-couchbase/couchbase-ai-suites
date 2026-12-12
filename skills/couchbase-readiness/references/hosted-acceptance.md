# Verify a hosted application from its real runtime

Use this checklist when enabling Live mode, moving a working local app to hosting, or repairing a deployment. It is not required for a documentation-only task. Test only the selected features, using authorized synthetic records and a bounded budget.

## Establish the path

Record the deployed revision, runtime, selected services, private endpoint aliases and network admission mechanism. Verify the SDK/runtime combination and request lifetime in the hosting provider's current documentation. A page loading only proves the frontend was served.

Use [Connection](../../couchbase-connection/SKILL.md) to test the actual backend's DNS/TLS, authentication and collection access. The developer laptop's successful request does not establish hosted access. Keep credentials server-side, and use the runtime's approved egress rather than website visitors' addresses.

## Acceptance checks

| Check | Required observation |
|---|---|
| Normal request | The deployed backend reads the intended source, invokes each selected live service and returns an answer with matching receipts. Verify the actual inference path if fallback exists. |
| Dependency failure | A controlled adapter failure produces an explicit failed/unavailable state. It must not silently return sample data under a Live label. Do not disrupt a shared production dependency to test this. |
| Simulated mode | Deliberately selecting Simulated makes no live-service calls. Show estimates as estimates; do not represent replayed values as new measurements. |
| Budget exhaustion | A scoped test budget refuses new paid dispatch before the limit is exceeded, including concurrent requests and outstanding reservations. Use an isolated test counter; do not consume or reset another user's allowance. |
| Two visitors | Independent authenticated sessions cannot read or alter each other's private results, history, memory or traces. Test a foreign run ID as well as ordinary UI navigation. |
| Reset and deletion | Reset affects only its owner's authorized records. The other session remains unchanged. Verify the backing state, not just the cleared screen. |
| Duplicate and stale requests | A repeated action or late worker cannot apply a write twice or overwrite a newer decision. Check the authoritative receipt and version. |
| Restart or cold start | Required sessions, budget counters and receipts survive the intended deployment lifecycle. Process memory alone is not a shared durable store. |
| User-visible evidence | Sources, timing, usage and cost labels correspond to that request. Missing usage remains unknown; a working fallback does not turn a failed primary path into a pass. |

Identity comes from a verified server session, not an untrusted body field, forwarded IP header or model-selected user name. Apply ownership checks on reads, writes, approval, history, reset and trace lookup. Use separately scoped shared records only where the product intentionally requires them.

## Durable limits and honest readiness

Reserve bounded exposure atomically before a paid call, across workers and deployments. Include every paid route the app exposes. Settle from reported usage; retain a conservative allowance when usage is missing. Counters measured in requests or steps are not automatically dollar caps. Follow [Billing](../../couchbase-billing/SKILL.md) for the ledger and known exclusions.

Keep an unverified required path unavailable. Optional features can be disabled visibly while the verified path works. Retest affected checks after credential, network, adapter or model changes. An environment flag that says verified is not a receipt.

Save a short table with deployed revision, test, result, evidence, missing check and next step. Use the [operation ledger](../../couchbase-evaluation/references/evidence-ledger.md) to distinguish historical local success from current hosted behavior. Native service contracts come from the relevant official guides, including [AI Functions](https://docs.couchbase.com/ai/build/ai-functions.html) and [Agent Tracer](https://docs.couchbase.com/ai/build/agent-tracer/add-spans-callbacks.html); these acceptance checks are application guidance, not a claim that the services provide every control automatically.
