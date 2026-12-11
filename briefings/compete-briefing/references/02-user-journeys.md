# 2. User journeys

All journeys describe the proposed Compete behavior.

## Ask: from a question to a supported answer

Example: "What evidence supports this performance claim, and under what conditions?"

1. The person signs in. The backend verifies the account is one of the permitted pilot users and resolves their role and source access.
2. The app checks for a valid existing answer. A matching question alone is insufficient: the evidence version, permissions, model/settings and freshness must also match.
3. If reuse is unsuitable, retrieve only permitted records. Use exact lookup for known report IDs, keyword retrieval for exact terms, and evaluate vectors for semantic questions.
4. Send selected evidence and citation identifiers to the answering model through the chosen AIDP path.
5. Check the returned citations against the actual retrieved sources. Do not display an invented source as valid.
6. Show the answer, source links, checked date, applicable limits and any unresolved conflict.
7. Record timing, token usage when available, estimated cost and trace identifiers. An unknown usage value must remain unknown.

If no evidence supports the answer, the useful response is a clear gap and a suggested permitted next step, such as requesting a test or adding an approved source. Do not silently substitute general model knowledge for internal evidence.

## Run: from a gap to a bounded test

Example: "We do not have evidence for this concurrency level. Can we run the approved test?"

1. Select a versioned test template. Capture dataset version, questions, model, settings, scorer, concurrency and environment requirements.
2. Check permissions and search for a reusable completed run with the same fingerprint and freshness.
3. Estimate total incremental cost. Include setup, loading, embeddings, inference, grading, infrastructure time and cleanup allowance.
4. Admit the job only if the per-job and shared budget have room. Save a reservation atomically so simultaneous submissions cannot each spend the same balance.
5. Queue the job. Initially allow one heavy job and preserve separate bounded capacity for interactive questions.
6. The scheduler dispatches resumable work. Save progress and attempt receipts durably, not in a browser tab.
7. Show Waiting, Preparing, Running, Grading, Completed, Failed or Cancelled. Explain the last successful step and what remains.
8. Keep failures and partial results. A failed benchmark is useful evidence if its conditions are recorded.
9. Export results, reconcile available costs, verify temporary-resource cleanup, and make the report available for review.

A user closing a laptop should not abandon a server-side job. This behavior must be implemented and tested before it is promised.

## Share: from internal result to external evidence

A completed run starts as an internal draft. A technical reviewer checks the claim, comparison, source, method and caveats. A publishing owner checks redaction and the intended audience. Competitor claims follow the agreed legal review process.

Approval applies to a specific content and evidence version. Editing it afterward invalidates the old approval. Publish a sanitized static artifact through the approved channel, without internal prompts, documents, credentials or job controls. Record publication and review dates. Source changes should trigger review or withdrawal.

## What the screens should communicate

| Screen | What a reader should understand |
|---|---|
| Overview | Recent work, open review requests and changed sources |
| Ask / Research | Answer, sources, freshness, limits and measured request details |
| Run / Performance | What the test does, estimated cost, queue position, progress and stop reason |
| Results | Data/config versions, outcome, errors, quality, timings, cost labels and cleanup |
| Knowledge | Source owner, access, import state, version and last checked date |
| Review | Exact draft under review, reviewer decision and outstanding issues |
| Admin | Budgets, usage, roles, failed jobs and service health, without revealing secrets |

Simulation screens should carry a visible simulation label. Demonstration metrics must not be mistaken for billed spend or completed acceptance.

## Waiting without confusion

Show completed work and the current phase rather than a spinner alone. Estimate remaining time from measured throughput only after enough observations exist; label it as an estimate. Separate queue time from execution time and preparation from model inference. A long embedding import is different from a stalled request.
