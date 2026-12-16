# What we tested

These figures describe the suite's December 2026 evaluation. Use them to explain the scope of prior work. Size a new deployment from its own workload.

| Test | What happened | How to interpret it |
|---|---|---|
| Search | 300,000 records. The same 3,652 queries ran against three methods with 2, 8 and 32 workers. All 32,868 query tasks finished without reported errors. | The tasks include repeated questions. A merged task used two native requests. The count covers all methods together. |
| Natural questions | At 32 workers, top-10 hit rates were 84.62% for vectors, 44.79% for keywords and 74.94% for the equal-weight merge. | A hit means an expected passage appeared in the first ten results. Answer correctness and exact-neighbor recall require separate tests. |
| Exact codes | Keyword search found all 200 expected code targets in the top ten at 32 workers. | These codes were part of the same 300,000-record comparison. |
| Agent Memory | 999 of 1,000 users completed. One timeout left five checks unevaluated out of 5,000. | Recall sometimes returned an old fact alongside a correction. Check the authoritative version and effective time. |
| Read-only MCP | 20 of 20 tasks succeeded with 41 native trace events. An attempted write was denied. | These results cover the tested read-only flows. |

## Limits

- The completed three-method comparison stops at 300,000 records. An earlier larger keyword run does not establish vector performance at that scale. This suite did not run a head-to-head test against another database.
- Binary quantization (BQ) and BQ with rescoring were untested. Raw component bytes alone cannot establish actual index memory savings.
- The Server 8.5 variants in the evaluation plan were labeled **preview** and remain unverified here. Confirm current availability for the exact version and account before proposing them. Keep preview and generally available runs separate.

See the [retrieval evidence](../../couchbase-aidp-suite/references/retrieval-evidence.md) for individual methods and the [evaluation protocol](../../couchbase-evaluation/references/protocol.md) for scoring.
