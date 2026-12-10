# Frozen evaluation protocol

## Before any paid call

Record source commit, runtime/dependency versions, dataset download URL/revision/license/attribution, hashes, unique source IDs, question order, reference labels, model/region, prompt, output ceiling, index/embedding dimensions, filters, worker counts, scorer and budget. Verify licenses at download; if not licensed as expected, use authorized synthetic alternatives with a new label. Do not publish source data or derived content before checking redistribution rights.

Author references before outputs. Use the same questions, starting state and model when comparing one changed component. Freeze question source IDs separately from retrieval content; do not embed answer keys. Repeated calls increase reliability/load sample size, not the number of independent accuracy examples.

## Measurements

| Path | Required results |
|---|---|
| Search | hit@5, hit@10, MRR, valid query count, keyword/vector/merged/BQ/rescored variants where supported; exact-code slice separately |
| Classification | Correct/unique questions, 95% interval with method stated, macro F1, invalid labels, confusion pairs |
| Answers / summaries | Freeze a 1–5 rubric for faithfulness, coverage, brevity; model-grade 50; person reviews 10; show agreement only when completed |
| Load | Median, p95, p99, throughput, errors and retries at 2/8/32 workers; separate model, retrieval, queue and end-to-end |
| Size | Actual index bytes and measured memory, plus component-vector storage; BQ plus full-vector retention separately |
| Memory | Add/extract, native new-session recall, corrections, forget, isolation; storage/recall/selection/reader outcomes separately |
| Actions | Allowed reads/actions, required refusals, verified receipts, tracing, unauthorized operations and false completions |
| Cost | Estimate, allowance or billed on every figure; rates/time window, unknown usage retained, infrastructure and cleanup included |

Keep every raw grader reply in the authorized evidence store, including invalid JSON, truncation and length violations. If raw replies contain private data, never publish them. Store parse status and usage independently before validation so a parser exception does not discard evidence. Unusable grades remain ungraded in the denominator; do not silently drop them from a claimed pass rate. Summary means over valid grades must disclose valid/total.

Exact-value leak checks complement semantic grading. Human review means a person, not another AI. AI/AI independent review may be reported as such, without substituting it for the required person. Freeze disagreement handling and calibrate before treating a judge as authoritative.

## Missing a target

Preserve the run and original result. Write observed failure, likely cause with uncertainty, and one proposed fix. A separately authorized, separately labeled rerun changes one variable and preserves both results. Post-output changes are development tuning. A missed gate does not justify choosing easier questions, changing thresholds or claiming a different win.

## Stop and teardown

Use the stricter phase/total boundary and a cleanup reserve. Account for in-flight calls and retained reservations when authorizing new requests. Stop on secret exposure, unauthorized access or privacy leakage; protect raw evidence without repeating the exposed value. Do not change other owners' resources to unblock a test.

Export permitted evidence before deleting only resources created for the run. Capture creation/deletion receipts and a subsequent absence check. Record retained dependencies and charges rather than claiming everything is free or gone. Commit the frozen config, rerun command, source commit and sanitized raw-results manifest with the report.
