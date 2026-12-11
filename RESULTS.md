# Final-test status

Updated December 10, 2026. This page distinguishes existing evidence from the new final-test program. Routing checks, partial AI Functions load runs, a sustained-load reproduction and a paired stronger-model comparison are preserved. The full search embedding run is underway; the overall program is unfinished.

| Test | Current result | Safe to say |
|---|---|---|
| T1: 1M retrieval comparison | First 1,000 Titan embeddings completed with zero errors; full corpus embeddings running. Search comparison pending | No new keyword/vector/merged/BQ comparison is established. |
| T2: AI Functions improvement | 8,080 calls each at 2 and 8 workers, zero errors; 32-worker run stopped at the preset error threshold. Total 22,417 calls, 125 native service errors. Classification about 60% on both harder datasets. | Lower-load reliability does not establish high answer quality or high-load capacity. A sustained 32-worker reproduction again stopped at its error threshold. A paired 600-case Sonnet slice had zero service errors but mixed quality results; see below. |
| T3: sourced answers | Pending | No fresh 50-answer faithfulness result is claimed. |
| T4: 1,000-user memory | Pending live protocol and readiness | Earlier small memory checks do not prove the new scale target. |
| T5: read-only MCP | Pending live protocol and readiness | Tool instructions alone do not prove read-only enforcement or complete traces. |
| T6: JSON/CSV | 15/15 offline parser/preview checks; 12/12 existing tool tests | Flat JSON/CSV and explicit bad-input rejection work in these tests. Nested selected fields require normalization; this is not live loading. |
| T6: PDF/S3 Workflows | Not verified in this program | Verify bucket access, integration credentials and Workflow prerequisites separately; do not repeat an outdated blanket AWS blocker. |
| T7: one-prompt builds | Four synthetic build cases frozen; isolated 16-skill layout checked. Live clean-environment trials pending | Under 60 minutes and four successful apps are targets, not promises. |
| T8: routing | Attempt 1: 15/20; one development retry: 16/20; target 19/20 missed | One entry point is implemented, but exact group/specialist selection remains inconsistent. No full-agent execution was tested in T8. |
| T9: billed costs | Current project billing access verified; export includes earlier programs and cannot yet isolate this run | Model allowances and compute estimates are not invoices. Attributable billed totals remain unknown. |

[Current AI Functions baseline](evidence/ai-functions-baseline.md) · [Offline import checks](evidence/t6-json-csv.md) · [Full program evidence and log](https://github.com/john-couchbase/couchbase-memory-benchmark/tree/bench/final-suite-program-20261210/research/final-ai-suites-20261210)

No temporary resources were created for the suite/offline work. The offline checks cost $0. T8 model usage is estimated at $1.215854, with $8.456128 conservative allowance instead of verified billing; these figures are not additive. Historical costs are reported separately, never deducted twice or presented as new invoices.

The earlier $1.58 elapsed-time compute estimate was superseded by conservative clock-hour accounting. Attributable billing is still unavailable; consult the benchmark cost checkpoint for included reservations rather than adding them as charges. Every temporary SQL cluster from these stages has verified deletion evidence.

## Paired stronger-model comparison

The same 600 classification cases were compared with the saved Nova results. Banking77 changed from 221/300 to 193/300; CLINC150 changed from 190/300 to 264/300. All 600 Sonnet SQL requests completed without service errors. The answer cap, region and run time also changed, so this is not a pure model-only causal comparison or fresh validation. A larger model did not improve every dataset.

## Partial summary diagnostic

Only 46 of the original 50 summaries were available. The frozen judge parser accepted 27 responses. A separately labelled, free parsing diagnostic recovered 15 more saved responses, giving 42/50 usable grades; the original results were not overwritten. Eight cases remain unavailable or ungraded, and actual human review is pending. This does not complete the original 50-summary quality test. Judge usage is estimated at $0.50, not verified billed spend.

## Search preparation

The first 1,000 embeddings returned 1,024-dimensional vectors and 117,314 reported input tokens with zero errors. This verifies that connection and checkpoint path only. It does not establish retrieval quality, million-record search performance, binary quantization support or a production capacity claim. The full embedding continuation reuses completed records and creates no cluster while preparing them.
