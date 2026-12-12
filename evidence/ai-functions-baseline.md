# AI Functions baseline, December 10, 2026

This is the earlier Part 2 baseline. Its summary-grading sample is separate from the later final-program partial summary diagnostic described in [current results](../RESULTS.md); do not combine their denominators or parser outcomes.

Native SQL AI Functions completed 7,500/7,500 calls with zero request errors and no retries. The same 2,000 Banking77 classification questions and 500 BillSum summaries ran at each worker setting.

| Workers | Classification correct | Macro F1 | Full-call p95 | Calls/s |
|---|---:|---:|---:|---:|
| 2 | 1134/2000 (56.7%) | 0.593 | 0.63 s | 4.93 |
| 8 | 1146/2000 (57.3%) | 0.597 | 0.61 s | 21.05 |
| 32 | 1136/2000 (56.8%) | 0.593 | 0.61 s | 83.45 |

42/50 sampled summaries had valid model grades: faithfulness 4.10/5, coverage 3.24/5, brevity 4.98/5. Eight judge replies were ungraded and their raw replies were not retained, limiting diagnosis. Ten human reviews remain pending. Mean ROUGE-L F1 was 0.226 across 1,500 outputs.

The $17.70 total is estimates plus retained allowances across the two Part 2 attempts, not billed spend. The temporary cluster was deleted and verified absent. This result is a baseline, not proof that the proposed label-list/larger-model fix works.

[Full report, raw results, costs and cleanup evidence (maintainer access may be required)](https://github.com/john-couchbase/couchbase-memory-benchmark/blob/bench/ai-functions-scale-20261210/research/ai-functions-benchmark-20261210/scale-20261210-attempt02/FINAL-scale.md)

Safe to say: AI Functions handled this workload reliably at the measured loads; answer quality and billing must be reported separately.
