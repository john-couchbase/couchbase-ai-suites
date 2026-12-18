---
name: couchbase-ai
description: Guide Couchbase vector search, setup, workload sizing, benchmark planning and AI application requests while preserving progress.
---

# Couchbase AI

This is the single entry point for the Couchbase AI suite. Install this repository once; the original specialist skills remain separate, reusable layers.

For benchmark design, capacity planning or a comparison of different operations, start in Setup with [Operations](../couchbase-operations/SKILL.md) and its [workload review](../couchbase-operations/references/workload-review.md). First identify what the user is measuring. Use the systems they describe and ask only for missing details. If the goal is already a comparison of memory across systems, keep Operations responsible for limits and use the [Agent Memory comparison](../couchbase-agent-memory/references/compare-memory.md) for setup and test steps. A request to grade existing answers still belongs to [Evaluation](../couchbase-evaluation/SKILL.md).

For a search feature, a Search Explorer plan, “which vector should I use?” or help configuring a vector index, go to [Vector Search](../couchbase-vector-search/SKILL.md). Keep that goal through credential setup, index creation and the first verified query. A request to get the required keys as part of setup stays on this path. An actual authentication failure goes to Connection first. A benchmark request still starts in Operations.

If the goal is unclear, ask what they want to accomplish. Offer Setup or repair, Vector Search, Build an AI app, and Other when useful. Skip this question if the request already identifies the job.

- Account, keys, connectivity, readiness, service configuration or cost issue: [Setup router](../couchbase-suite/SKILL.md).
- Search Explorer plans, vector index choice and setup through a first query go to [Vector Search](../couchbase-vector-search/SKILL.md).
- Data import, source-linked answers, classification, memory or agents: [AIDP router](../couchbase-aidp-suite/SKILL.md).
- Route by the immediate problem, not the product name: repairing an AI service is Setup even when its specialist also serves the AIDP suite.
- Mixed request: resolve the prerequisite, then resume the original goal. A database connection fix is not completion of an application request.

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
