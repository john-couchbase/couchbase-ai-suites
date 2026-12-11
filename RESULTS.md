# Final-test status

Updated December 10, 2026. This page distinguishes existing evidence from the new final-test program. Routing checks and a partial AI Functions load run are preserved. Recovery diagnostics are prepared but have not run live.

| Test | Current result | Safe to say |
|---|---|---|
| T1: 1M retrieval comparison | Corpus and license frozen; complete pricing and capability checks pending | No new keyword/vector/merged/BQ comparison is established. |
| T2: AI Functions improvement | 8,080 calls each at 2 and 8 workers, zero errors; 32-worker run stopped at the preset error threshold. Total 22,417 calls, 125 native service errors. Classification about 60% on both harder datasets. | Lower-load reliability does not establish high answer quality or high-load capacity. Summary grading and stronger-model slice remain untested. |
| T3: sourced answers | Pending | No fresh 50-answer faithfulness result is claimed. |
| T4: 1,000-user memory | Pending live protocol and readiness | Earlier small memory checks do not prove the new scale target. |
| T5: read-only MCP | Pending live protocol and readiness | Tool instructions alone do not prove read-only enforcement or complete traces. |
| T6: JSON/CSV | 15/15 offline parser/preview checks; 12/12 existing tool tests | Flat JSON/CSV and explicit bad-input rejection work in these tests. Nested selected fields require normalization; this is not live loading. |
| T6: PDF/S3 Workflows | Not verified in this program | Verify bucket access, integration credentials and Workflow prerequisites separately; do not repeat an outdated blanket AWS blocker. |
| T7: one-prompt builds | Pending clean-environment trials | Under 60 minutes and four successful apps are targets, not promises. |
| T8: routing | Attempt 1: 15/20; one development retry: 16/20; target 19/20 missed | One entry point is implemented, but exact group/specialist selection remains inconsistent. No full-agent execution was tested in T8. |
| T9: billed costs | Current project billing access verified; export includes earlier programs and cannot yet isolate this run | Model allowances and compute estimates are not invoices. Attributable billed totals remain unknown. |

[Current AI Functions baseline](evidence/ai-functions-baseline.md) · [Offline import checks](evidence/t6-json-csv.md) · [Full program evidence and log](https://github.com/john-couchbase/couchbase-memory-benchmark/tree/bench/final-suite-program-20261210/research/final-ai-suites-20261210)

No temporary resources were created for the suite/offline work. The offline checks cost $0. T8 model usage is estimated at $1.215854, with $8.456128 conservative allowance instead of verified billing; these figures are not additive. Historical costs are reported separately, never deducted twice or presented as new invoices.

T2 model allowance is $13.959391; compute estimate is approximately $1.58, with other charges not yet established. The temporary cluster was deleted and absence verified. No live recovery run is claimed.
