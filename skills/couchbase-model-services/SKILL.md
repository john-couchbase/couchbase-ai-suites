---
name: couchbase-model-services
description: Verify AIDP embeddings, completion and native SQL AI Functions as separate inference paths.
---

# Models and AI Functions

Use [Setup](../couchbase-aidp-setup/SKILL.md) for credentials and network prerequisites. Verify current regional model IDs, capabilities, pricing and [request format](https://docs.couchbase.com/ai/api-guide/api-use.html). A model being listed does not prove embeddings, streaming, native tools or strict schemas work.

Direct completion, embedding and SQL inference need separate checks. Use the public Model Service endpoint, normalize `/v1` once and keep tokens server-side. Request bounded output and preserve reported usage; do not silently switch providers or models when a test fails.

For native SQL AI Functions follow [the installation guide](https://docs.couchbase.com/ai/build/ai-functions.html), confirm the cluster's actual prerequisites and installed binding, then run a minimal synthetic function through its Query endpoint. `SELECT 1`, direct inference and a custom HTTP wrapper do not validate native AI Functions. HTTP 200 with nested query errors is a failure.

When an AIDP-only flow is required, model inference must pass through Model Service, directly or through a verified native SQL binding. Disclose any service-internal provider dependencies. Check access scope, model region and expiry before one bounded retry; never log raw bindings or keys.

Before a batch, confirm input length and allowed labels, freeze one small and one larger model comparison if approved, and count invented labels as failures. Save raw output and usage before parsing. Healthy-but-failing bindings, low summary coverage and nondeterminism follow [Known issues](../couchbase-operations/references/known-issues.md); use the [evaluation protocol](../couchbase-evaluation/references/protocol.md) for confidence intervals and unique-row denominators.

For a complete native SQL setup or a Healthy-but-failing binding, use [SQL start to finish](references/sql-start-to-finish.md). It separates database access, Model Service access, binding readiness and actual query success.

For a bounded direct-completion connection check, use `scripts/probe_model.py --endpoint <verified-base-url> --model <verified-model-id>`. It reads `CB_MODEL_TOKEN` from the private environment or prompts without echo in a terminal. It makes one request, refuses redirects, reports only status and usage, and never prints response text. This check does not test native SQL, embeddings, tool calling or quality.

Use [Provision and probe](../couchbase-readiness/references/provision-and-probe.md) to persist sanitized responses before parsing and report connection readiness separately from answer quality.
