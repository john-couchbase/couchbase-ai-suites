---
name: couchbase-ai
description: Route Couchbase Setup, Vector Search, Search Explorer plans and AIDP app requests to the right suite, preserving progress through setup, testing and repairs.
---

# Couchbase AI

Start here for all three suites. Reuse the user's plan, choices, completed checks and pending task. If the goal is unclear, ask what they want to accomplish. Offer setup or repair, search, building an AI app and a free-text option only when helpful.

| Goal | Suite |
|---|---|
| Connect to Couchbase, repair a service, check readiness or manage cost | [Setup router](../couchbase-suite/SKILL.md) |
| Choose a vector or index, use a Search Explorer plan, configure retrieval or verify a query | [Vector Search router](../couchbase-vector-search-suite/SKILL.md) |
| Import data, answer with citations, classify records, remember preferences or build agents | [AIDP router](../couchbase-aidp-suite/SKILL.md) |

Use the Vector Search router for “which vector should I use?” and requests to get the necessary keys as part of search setup. A concrete authentication error goes first to [Connection](../couchbase-connection/SKILL.md). Retry the interrupted search after access works. Keep a larger app's goal when it needs help with one index. If retrieval already works and the request is about citations, continue with the app.

For benchmark design, capacity planning or a comparison of different operations, start in Setup with [Operations](../couchbase-operations/SKILL.md) and its [workload review](../couchbase-operations/references/workload-review.md). First identify what the user is measuring. Use the systems they describe and ask only for missing details. If the goal is already a comparison of memory across systems, keep Operations responsible for limits and use the [Agent Memory comparison](../couchbase-agent-memory/references/compare-memory.md) for setup and test steps. A request to grade existing answers still belongs to [Evaluation](../couchbase-evaluation/SKILL.md).

## Choose the owner of the next step

When the immediate job is known, select its specialist rather than stopping at a router to repeat discovery. Keep the routing group tied to that job, not to the surrounding application:

- Service-specific inference or SQL-function diagnosis goes to [Model Service](../couchbase-model-services/SKILL.md) in Setup. Use Operations for an unknown failing layer, cross-service diagnosis or resource lifecycle work.
- Spending, invoices and budget reconciliation go to [Billing](../couchbase-billing/SKILL.md) in Setup, even when the spend came from an AI application.
- Finding evidence and answering from documents goes to [Search](../couchbase-search-cache/SKILL.md) in AIDP. File preview or an access check may be its prerequisite, not a reason to restart the router interview.
- Loading, mapping or extracting source data goes to [Bring your data](../couchbase-bring-your-data/SKILL.md) in AIDP, including intake for unsupported formats. That specialist must disclose unsupported ingestion and hand off only the missing prerequisite; it must not pretend the JSON/CSV importer handles every format.

An explicit connection/authentication failure still goes to Connection first. Preserve the pending data or search task and return to it after verification.

## Carry the conversation forward

Read [Journey state and handoffs](references/journey.md) before a multi-step workflow. Keep a private, sanitized progress record in the user's workspace, outside Git. Reuse the user's choices, constraints, completed receipts and current failure. Do not restart the four questions after every specialist handoff. Separate user decisions from suggested defaults.

Every layer returns: what was verified, evidence location, what failed, and the exact next step. A new question may temporarily branch the journey; preserve the pending goal. Recheck expiring access and environment changes before resuming. If a user says a key was fixed, verify that connection first, then resume the saved data step without repeating the interview. Never equate an old pass with current readiness.

Use only relevant skills. A user should not need to know layer names, install another repository, or repeat their data description. Setup, Vector Search and AIDP can share prerequisites and then return to the pending step. Use the user's tools and approved environment; installation does not grant account access or spending permission.

## Finish with proof

Return a working artifact only after its acceptance checks pass. Otherwise name the unfinished step and preserve a resumable state. Report chosen layers, measured results, cost labels, limitations and next action on one screen. A guide, mock, generated scaffold or offline contract test is not a deployed app or a live benchmark.
