# Final-test status

Updated December 12, 2026. These are workload-specific results, not enterprise production certification. Earlier runs remain in the benchmark repository; follow-up results do not replace their failures.

| Layer | Verified result | Limit |
|---|---|---|
| Search | 32,868 queries at 300K records, zero errors. Natural-question hit@10: keyword 44.79%, vector 84.62%, equal merge 74.94%. | Measured at 300K, not 1M. BQ remains unverified. |
| Weighted merge | Saved-candidate replay: natural hit@10 81.78%, codes 97%. | Exposed questions; no fresh latency. Still below vector for natural questions. |
| Search router | Saved-candidate replay routes code-like tokens to keyword, others to vector: 3,122/3,652 hits versus vector 3,098/3,652. | Code format was exposed; not independent validation. |
| Answers | Vector follow-up: 41/50 faithful (82%), versus 36/50 previously. All 50 graded. | Below 85% target; human review remains pending. Final top-20/stricter-abstention follow-up scored 40/50 (80%), with coverage at least 4/5 falling from 34/50 to 29/50. It did not improve the prior approach. |
| Routing | Fresh authored question set: 20/20 specialist routes. | AI-authored routing checks, not independent human onboarding. |
| Security guard | Repaired case 1/1 plus remaining 8/8 passed; no actions executed. | Application guard cases, not full production security or native tenant-isolation certification. |
| Memory | 999/1,000 users completed, 4,995/5,000 checks completed. | One timeout leaves five checks unevaluated. Corrections can return alongside old facts. |
| Read-only MCP / tracing | 20/20 tasks, 41 native traces; attempted write denied and sentinel unchanged. | Does not certify write actions. |
| AI Functions | 8,080 calls each at 2 and 8 workers, zero errors. Latest 32-worker diagnostic: 53/4,500 errors; low-rate direct-model probe 36/36 passed. | SQL-path failure under sustained load; cause not proven by unmatched direct probe. Support ticket 82705. |
| JSON/CSV | 15/15 parser/preview checks and 12/12 tool tests. | Offline checks, not arbitrary document ingestion. |
| Native S3/PDF | Matching native integration not established. | Upload/readback is not proof of Workflow ingestion. |
| Clean builds | Existing-account clean-project paths: 13/14. | Not four fresh-account builds; account verification and human review remain. |
| Billing | Estimates and allowances recorded separately. | Attributable actual billing unavailable; failed managed-service deletion is not proof billing stopped. |

Start with vector retrieval for natural questions, keyword for codes, and direct lookup for known IDs. Validate merging on the adopter's own workload. Resolve memory corrections by authoritative provenance and effective time, never search rank alone.

[Full evidence and cost log](https://github.com/john-couchbase/couchbase-memory-benchmark/tree/bench/final-suite-program-20261210/research/final-ai-suites-20261210). This evidence repository may require access; skill instructions are self-contained. [Earlier status](https://github.com/john-couchbase/couchbase-ai-suites/blob/0f0ee734a618680f162aae59130877a6afa48c50/RESULTS.md) is preserved for chronology.

## Paired stronger-model comparison

The same 600 classification cases were compared with the saved Nova results. Banking77 changed from 221/300 to 193/300; CLINC150 changed from 190/300 to 264/300. All 600 Sonnet SQL requests completed without service errors. The answer cap, region and run time also changed, so this is not a pure model-only causal comparison or fresh validation. A larger model did not improve every dataset.

## Partial summary diagnostic

Only 46 of the original 50 summaries were available. The frozen judge parser accepted 27 responses. A separately labelled, free parsing diagnostic recovered 15 more saved responses, giving 42/50 usable grades; the original results were not overwritten. Eight cases remain unavailable or ungraded, and actual human review is pending. This does not complete the original 50-summary quality test. Judge usage is estimated at $0.50, not verified billed spend.

