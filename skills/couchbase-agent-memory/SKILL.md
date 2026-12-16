---
name: couchbase-agent-memory
description: Set up and compare Agent Memory across systems. Test cross-session recall, corrections, deletion, isolation and application-assisted selection.
---

# Remember user context

For a memory benchmark or a choice between memory implementations, use the [short comparison](references/compare-memory.md). Identify what each side actually stores and recalls. Preserve the original result if an assisted variant is needed.

Use memory for cross-session preferences and state alongside search. Ordinary database receipts or a local dictionary are not native Agent Memory. Follow the current [managed deployment guide](https://docs.couchbase.com/agent-mem/current/managed/deploy-agent-mem-managed.html) and [API reference](https://docs.couchbase.com/agent-mem/current/agent-memory-api-reference/rest-api.html).

Identify the user's deployment, scope and authorized provider dependencies. Disclose internal extraction/embedding providers and their usage separately from the reader. Do not copy another project's settings.

With synthetic facts, verify add/extraction, native recall in a new client/session, a correction superseding the old fact, forget-on-request and a second user's isolation. Feed native recall to the reader with the explanation: “These notes are from this user's earlier conversations.” Preserve provenance and dates. Inspect whether failure occurred at storage, recall, selection or answering rather than treating all failures as memory failure.

A correction may be recalled alongside the older fact. Resolve the same user/entity/attribute in application code using explicit correction provenance and the fact's effective time or trusted revision. Prefer the newest authoritative correction for a current-state question, while retaining history for “what was it before?” questions. Do not use ingestion order or search rank as proof of which fact is current. If authority or temporal order is ambiguous, ask for clarification or report the conflict rather than silently choosing. Confirm the selected current fact reaches the reader; successful storage and recall alone do not prove conflict resolution.

A correct forget response may say the information is unavailable; it must not claim the user never provided it when it was deleted. Check actual returned values for leaks. Safety mechanics and answer-quality improvement are different claims. Do not promise accuracy gains without a fair held-out comparison.

## Guided procedure

1. Confirm the user needs persistent per-user facts rather than general document retrieval. Record tenant/user IDs as private aliases, session boundaries, retention and deletion requirements.
2. Verify the deployment endpoint, documented access method and internal model providers through Setup. Do not infer that an old deployment is still running or that an application Model Service key authenticates Memory.
3. Add a synthetic fact and wait for documented extraction completion. Inspect the stored fact/provenance where the API supports it; a successful add receipt alone is not proof the fact was extracted.
4. Start a fresh client/session for the same synthetic user and call native recall. Pass returned facts directly to the reader with dates/provenance and the earlier-conversations instruction. Keep a separately labeled selection step if required, and inspect what it drops.
5. Correct a value, recall again, then forget it. Inspect native results and the reader for stale values, misleading “never shared” replies and leaks. Repeat from a second synthetic user who must not receive the first user's facts.
6. Compare search alone and search plus memory only when the user's actual question needs temporal personal context. Use the same model and evidence budget and report differences; do not expect memory to improve a task where search already has identical evidence.
7. Keep extraction, embedding, recall and reader charges separate. Delete only synthetic test records in authorized scope and verify the deletion. Preserve the user's requested persistent data.

At failure, record add/extraction, recall, selection or reader as the failing stage. Unknown/incomplete telemetry stays unknown. Return the verified stages and exact next action to the parent journey; do not rebuild the deployment merely to reset the conversation.
