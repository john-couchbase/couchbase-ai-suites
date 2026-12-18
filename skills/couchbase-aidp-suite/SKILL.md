---
name: couchbase-aidp-suite
description: Build and evaluate a small Couchbase AI application from the user's data, choosing layers and resuming setup or troubleshooting without losing the user's goal.
---

# Build with Couchbase AI Data Plane

For capacity or performance comparisons, go directly to the [workload review](../couchbase-operations/references/workload-review.md) in Setup. Start with the operation to measure and skip the app interview. Resume the chosen application layer afterward.

Use the [top router's journey state](../couchbase-ai/references/journey.md). Ask only missing questions, at most four, one at a time. Offer a contextually recommended choice first and an Other/free-text route. If the host supplies Other automatically, do not duplicate it.

1. What data do you have? Documents, product catalog, tickets or reviews, conversations, orders or records, Other.
2. What should it do? Answer with sources, search, tag or summarize rows, remember users, take actions, Other.
3. Where is it? Paste, JSON/CSV, PDF, Amazon S3, Other.
4. Do you have a Capella account? Yes, No, Other. Before a trial or paid resource, explain current eligibility, cost and approval requirements.

Before setup, estimate time as a range with prerequisites and uncertainty. Under 60 minutes is a T7 test target, not a customer promise. Never request a full confidential dataset in chat: inspect an authorized local file or schema/sample under the user's data policy.

For a vector index decision or implementation, hand the query, constraints and completed checks to [Vector Search router](../couchbase-vector-search-suite/SKILL.md). Resume the application at the first unanswered step.

## Choose the smallest useful path

These are candidate choices to compare, not universal benchmark wins. Check [what we tested](../couchbase-operations/references/tested-scope.md) before claiming a measured advantage.

| Data | Candidate layers | Use when | Avoid when |
|---|---|---|---|
| Manuals, articles, PDFs, contracts | Workflows when supported; Search; Model Service | Natural-language questions need cited passages | Exact field/ID lookup is enough |
| Catalog or text plus fields | Vector and keyword retrieval, filters, merged ranks | Meaning and codes/price/category both matter | Every request is an exact ID |
| Short tickets, reviews, emails | Native SQL AI Functions | Batch labeling or summarization | A single interactive question is the actual need |
| User conversations | Agent Memory plus Search for shared knowledge | Per-user facts must survive sessions | Knowledge is the same for everyone |
| Orders or shipments | Exact authorized lookup, read-only MCP, Tracer | An agent needs current operational evidence | SQL reporting already answers the request |
| Numbers, IDs, structured logs | SQL or key-value access | Counts, filters and exact lookups | Vectors add no evaluated benefit; logs with prose may still need search |

Read [layer decisions and limitations](references/layer-decisions.md) before choosing retrieval, model size or ingestion. Read [build and acceptance path](references/build-path.md) before implementing. Workflows prerequisites must be verified; direct import is a separately labeled fallback, not proof of Workflows.

## Execute and resume

1. Preview data locally with [Bring your data](../couchbase-bring-your-data/SKILL.md); reject malformed records explicitly.
2. Use [Setup](../couchbase-suite/SKILL.md) for only missing prerequisites and return here at the recorded step.
3. Load data with receipts; select [Search](../couchbase-search-cache/SKILL.md), [Models / SQL](../couchbase-model-services/SKILL.md), [Memory](../couchbase-agent-memory/SKILL.md), [Actions](../couchbase-actions/SKILL.md) as needed.
4. Add [Tracing](../couchbase-agent-observability/SKILL.md) and [Billing](../couchbase-billing/SKILL.md). Evaluate [Cache](../couchbase-cache/SKILL.md) only after a baseline.
5. Write 20–50 questions and reference answers from authorized sources if none exist. Freeze them before outputs, include abstentions and boundaries, and request source-owner review where judgment matters. Agent-authored answers are not independent human truth.
6. Use [Evaluation](../couchbase-evaluation/SKILL.md) for side-by-side comparisons. Build a small private app through the chosen backend and verify it from the intended runtime.
7. Show what was chosen, why, measured quality/speed, labeled cost, and unproven pieces. Return working files, run instructions and the private handoff.

The shipped JSON/CSV CLI is usable offline and has a live adapter, but does not automatically provide every layer, arbitrary-format ingestion or a production web app. Unsupported inputs retain their stage and exact prerequisite rather than being silently converted or discarded.
