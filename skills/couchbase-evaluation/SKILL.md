---
name: couchbase-evaluation
description: Design and report source-linked AIDP checks with frozen criteria, variation checks and separate retrieval, answer and safety outcomes.
---

# Test your own workload

For a performance test, reuse the agreed scope from the [workload review](../couchbase-operations/references/workload-review.md). If the systems perform different operations, return to Operations to separate the tests.

Start with the user's questions and expected sources, authored before outputs are seen. Include answerable, unanswerable, stale-fact, cross-user and deletion cases relevant to the selected layers. Freeze dataset revision, prompt, model, retrieval settings, scoring and budget before the run.

Measure run-to-run variation on a fixed subset before interpreting small differences. Compare the same questions and initial state with one change at a time. Changes made after examining results are development work on exposed cases; preserve originals and use new questions for fresh validation.

Separate retrieved evidence, answer correctness, refusal correctness and exact-value leakage. Source coverage alone is not semantic accuracy. Missing/unreadable grades remain ungraded and in the reported total. Calibrate any model judge against independently labeled answers; mark ambiguous references uncertain instead of forcing a favorable verdict. Human review is not interchangeable with another AI reviewer.

Report total/pass/fail/ungraded, sources, end-to-end and per-stage mean/p50/p95, throughput, reported tokens, usage-priced estimates and infrastructure separately. Include queueing in end-to-end time. Cached requests are a distinct workload with a disclosed repeat rate; do not generalize those savings to novel questions.

Stop a live lane on privacy leakage, unauthorized writes or its budget limit. A missed quality target is a result, not permission to retune and rerun. Use [Billing](../couchbase-billing/SKILL.md) for cost and [AIDP suite](../couchbase-aidp-suite/SKILL.md) to select repairs. The bundled own-data CLI reports source coverage and leaves answer quality for explicit review.

Use the [full frozen protocol](references/protocol.md) for comparisons and benchmark work, including p99, retrieval metrics, memory accounting, raw judge retention and cleanup. The suite's final-test matrix is a program-specific acceptance target, not proof of customer performance.

For capability audits and handoffs, use the [operation evidence ledger](references/evidence-ledger.md). Keep documented support, observed execution and current access constraints distinct.
