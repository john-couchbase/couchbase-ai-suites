---
name: couchbase-agent-memory
description: Verify native Couchbase Agent Memory storage, new-session recall, correction, deletion and user isolation.
---

# Remember user context

Use memory for cross-session preferences and state alongside search. Ordinary database receipts or a local dictionary are not native Agent Memory. Follow the current [managed deployment guide](https://docs.couchbase.com/agent-mem/current/managed/deploy-agent-mem-managed.html) and [API reference](https://docs.couchbase.com/agent-mem/current/agent-memory-api-reference/rest-api.html).

Identify the user's deployment, scope and authorized provider dependencies. Disclose internal extraction/embedding providers and their usage separately from the reader. Do not copy another project's settings.

With synthetic facts, verify add/extraction, native recall in a new client/session, a correction superseding the old fact, forget-on-request and a second user's isolation. Feed native recall to the reader with the explanation: “These notes are from this user's earlier conversations.” Preserve provenance and dates. Inspect whether failure occurred at storage, recall, selection or answering rather than treating all failures as memory failure.

A correct forget response may say the information is unavailable; it must not claim the user never provided it when it was deleted. Check actual returned values for leaks. Safety mechanics and answer-quality improvement are different claims. Do not promise accuracy gains without a fair held-out comparison.
