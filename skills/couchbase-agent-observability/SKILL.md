---
name: couchbase-agent-observability
description: Set up scoped tools and verify native Agent Tracer persistence without confusing local logs with remote evidence.
---

# Tools and tracing

Use the current [Agent Catalog](https://docs.couchbase.com/ai/build/integrate-agent-with-catalog.html) and [Agent Tracer](https://docs.couchbase.com/ai/build/agent-tracer/add-spans-callbacks.html) documentation. Verify required bucket/scope/collection names against the installed SDK; do not assume a local log is a stored trace.

Keep catalog lookup, tool invocation, permission checks, data change and trace readback separate. Scope database credentials and MCP tools to the permitted collections and operations. Use exact identifiers returned in the current authorized context. Authorization belongs in code and database permissions, not model instructions alone.

For actions, require a real tool receipt and verify it before saying success. A denial returns a refusal. Do not retry a write blindly; use idempotency and receipt lookup. A tool description saying read-only is not proof of enforced permissions.

Capture trace/request IDs, timing, model/token usage and sanitized tool outcomes. Read traces back through a separately authorized path, verify user isolation, and exclude keys and unnecessary private content. Missing traces stay missing; do not manufacture timings. Catalog, Tracer and Operational Insights are distinct capabilities and need separate verification.

## Guided trace setup

1. Identify the SDK/version and required destination from its docs. Record the collection alias and ownership; do not create arbitrary extra scopes.
2. Route destination creation and least-privilege write/readback access through Setup. Keep these permissions separate from model and MCP access.
3. Emit one bounded synthetic trace containing stage, start/end, status, correlation ID and model/tool metadata. Never include keys or private prompt bodies by default.
4. Read back the same trace using authorized access. Confirm parent-child relationships and that model/search/tool stages are present, including errors and refusals.
5. Exercise one success and one controlled failure. Compare expected calls with stored spans and report omissions. Local logs are diagnostic only.
6. For parallel tests, use isolated run IDs and verify completeness per lane. Export only authorized evidence before cleanup. Resume the application's original stage once trace readiness is verified.

For short-lived or parallel runtimes, follow [trace lifecycle and completeness](references/trace-completeness.md), including guaranteed completion, bounded export and independent remote reconciliation.
