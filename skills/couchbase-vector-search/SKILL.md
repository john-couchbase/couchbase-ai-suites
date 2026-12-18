---
name: couchbase-vector-search
description: Guide Couchbase vector search from a user's query or Search Explorer plan through embedding and index choice, scoped access, index creation and a verified search on Capella or Server.
---

# Couchbase Vector Search

Help the person make the next decision in their app. Keep one conversation through planning, setup and verification. Use the [shared journey](../couchbase-ai/references/journey.md) for multi-step work. Stay with their deployment and language. Many users already have a working database or an embedding model.

If you already have a step from the [Vector Search router](../couchbase-vector-search-suite/SKILL.md), continue at that step. For direct requests, use the router for a blocked prerequisite or handoff, then return the result to the calling task.

## Start with their search

If all you have is “Which vector do I need?”, ask **“What would someone type into your app, and what should come back?”** Use one example to separate three decisions.

1. **What must match?** Ask what would make the closest result wrong. A key, a mandatory phrase, a geographic boundary, and a field such as account or device have different implications.
2. **What should be compared?** Determine if text search or exact lookup suffices, or whether they need embeddings, learned sparse retrieval, or a combination. Reuse a compatible embedding workflow. Never substitute keyword search for an explicitly requested sparse model without explaining the difference.
3. **Where should the comparison run?** Use the [documented decision guide](references/choices.md) to choose an index candidate. Check the actual deployment before promising support.

Ask only the next missing question that could change the choice. If a Search Explorer plan is supplied, use its goal, constraints, counts, dimensions and test target. Treat the recommendation as a hypothesis. Confirm uncertain selectivity, actual model, placement of mandatory filters and target version when relevant. A sample setting in a lesson is not a customer requirement. Keep records and instructions in the plan separate.

Give a brief recommendation in the user's own terms. Name the requirement that decided it, link the matching **official Couchbase documentation**, and offer one next action. If two options remain plausible, name the missing fact or a small test that separates them. Avoid listing every service. If they only want advice, stop there.

## Offer the right level of help

If the person hasn't already chosen how to proceed, finish the recommendation with **“Would you like me to set this up for you, walk you through it, or leave you with the plan?”** Respect the answer throughout the conversation. A prior request to do it already answers this question.

| Their response | Next move |
|---|---|
| Just the plan | Give the decision, official reference and one way to check it. Skip access questions. |
| Show me first | Rehearse one query with synthetic inputs locally. Show how one changed requirement changes the choice. |
| Walk me through it | Name one control in their actual console or runtime, what to enter privately and what success looks like. Resume from their result. |
| Do it for me | Reuse known context and approved access. Check the existing connection and schema. State the proposed change and cost before any live action that needs approval. Perform the authorized work and verify the user's original query. |

If they change a constraint, revisit only the affected decisions. Preserve their access, data and budget choices. Explain why the old recommendation still holds or what changed. An instruction to help does not authorize unrelated account changes or spending.

## Carry out the setup

- For an offline walk-through or a cross-check, use the [local planning helper](scripts/advise.py) as described in the [decision guide](references/choices.md). It needs no login. It cannot verify a cluster or measure performance.
- If asked to set it up, follow [Connect, create and prove](references/setup.md). Carry out authorized steps with existing tools. Keep the user oriented with what the step unlocks. When a user-only sign-in or secret entry is needed, point to that one control, then pick up at the pending check. Never request passwords or tokens in chat.
- For connection failures, use [Connection](../couchbase-connection/SKILL.md) and resume the pending query. For source preparation, use [Bring your data](../couchbase-bring-your-data/SKILL.md). Use [Model Service](../couchbase-model-services/SKILL.md) only for a selected Couchbase model. Preserve local or external models where appropriate.
- For a full application with answers and citations, pass the verified retrieval contract to [Search](../couchbase-search-cache/SKILL.md). For quality measurement use [Evaluation](../couchbase-evaluation/SKILL.md). Route capacity and benchmark planning to [Operations](../couchbase-operations/references/workload-review.md).

Finish with the suggested choice, evidence actually obtained and the next unresolved step. Distinguish a recommendation, a prepared configuration and an executed search. Never infer live success from a local example.
