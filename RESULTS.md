# Final-test status

Updated December 10, 2026. This page distinguishes existing evidence from the new final-test program. Live routing checks have finished; AI Functions setup is underway.

| Test | Current result | Safe to say |
|---|---|---|
| T1: 1M retrieval comparison | Pending pricing, corpus/license and capability checks | No new keyword/vector/merged/BQ comparison is established. |
| T2: AI Functions improvement | Native classification and summary probes passed; frozen 24,240-call run pending. Earlier baseline: 7,500 calls, zero request errors, 56.7–57.3% classification | Reliable calls did not establish high classification quality. The licensed quality/load comparison and stronger-model slice remain untested. |
| T3: sourced answers | Pending | No fresh 50-answer faithfulness result is claimed. |
| T4: 1,000-user memory | Pending live protocol and readiness | Earlier small memory checks do not prove the new scale target. |
| T5: read-only MCP | Pending live protocol and readiness | Tool instructions alone do not prove read-only enforcement or complete traces. |
| T6: JSON/CSV | 15/15 offline parser/preview checks; 12/12 existing tool tests | Flat JSON/CSV and explicit bad-input rejection work in these tests. Nested selected fields require normalization; this is not live loading. |
| T6: PDF/S3 Workflows | Not verified in this program | Verify bucket access, integration credentials and Workflow prerequisites separately; do not repeat an outdated blanket AWS blocker. |
| T7: one-prompt builds | Pending clean-environment trials | Under 60 minutes and four successful apps are targets, not promises. |
| T8: routing | Attempt 1: 15/20; one development retry: 16/20; target 19/20 missed | One entry point is implemented, but exact group/specialist selection remains inconsistent. No full-agent execution was tested in T8. |
| T9: billed costs | Pending current billing access check | Prior billing export was denied; new program figures remain labeled estimates/allowances until billed evidence arrives. |

[Current AI Functions baseline](evidence/ai-functions-baseline.md) · [Offline import checks](evidence/t6-json-csv.md) · [Full program evidence and log](https://github.com/john-couchbase/couchbase-memory-benchmark/tree/bench/final-suite-program-20261210/research/final-ai-suites-20261210)

No temporary resources were created for the suite/offline work. The offline checks cost $0. T8 model usage is estimated at $1.215854, with $8.456128 conservative allowance instead of verified billing; these figures are not additive. Historical costs are reported separately, never deducted twice or presented as new invoices.
