# 8. Evidence, sources and honest claims

## How to use this snapshot

Dated December 11, 2026. This is a public-safe summary of the current Compete planning document and related benchmark reports. It is not a live status feed. The writer read the current 17-tab planning document; the figures below are attributed to that planning snapshot, not independently rerun by this skill.

The current plan takes precedence over the earlier VM proposal for the pilot direction. Recommended implementation details in the other references elaborate the plan and remain proposals.

## Evidence register

| Statement in the planning snapshot | What it supports | What it does not support |
|---|---|---|
| AI Functions completed 7,500 calls with zero errors at three load levels | Reliability of the specified tested run | Universal summary quality or unlimited sustained throughput |
| Heavier AI Functions runs encountered errors | Need to investigate workload-specific operating limits | A proven root cause or a promise that the issue is fixed |
| 628,653 records were loaded/indexed; 3,652 keyword searches completed without errors | Preparation and keyword execution at that measured corpus size | Completed vector comparison, PDF ingestion, or 1-million latency |
| Vector comparisons remain unfinished | A visible gap | A winning retrieval method |
| S3 upload and readback are verified | Object upload/read path worked | Native S3-to-Couchbase Workflow ingestion |
| Compete screens show intended journeys | Design and presentation of the concept | Production identity, durable workers or a live integrated backend |
| About $300/month is discussed | Pilot planning target | A current vendor quote or billed total |

Do not extrapolate response time from one corpus size to another. Avoid "we proved the whole stack" when only components ran. If a reader asks for detailed scores or today's status, inspect the current report or explicitly state that access is unavailable.

## Project sources

**Planning document, permission-controlled:**  
https://docs.google.com/document/d/1PdsWIrWC54qdRD2NFFxgot52bjnQ1YJTWOC83SMzdfw/edit

Relevant tabs: Overview; Where AIDP fits; Pilot cost assumptions; Scope & first test; Success criteria; Trust & operations; the Team, Field and Scale sections.

This public briefing is self-contained so access to the Google Doc is not required. Its sharing permissions have not been widened by publishing this skill.

**Compete interface example:**  
https://couchbase-compete-demo.vercel.app/

Treat it as the simulation described in the snapshot unless a new verified release says otherwise. Sample competitor statements and dashboard figures are illustrative, not product claims or actual billing.

**AI Functions report:**  
https://github.com/john-couchbase/couchbase-memory-benchmark/pull/2

**Final benchmark program, evolving branch:**  
https://github.com/john-couchbase/couchbase-memory-benchmark/tree/bench/final-suite-program-20261210/research/final-ai-suites-20261210

Benchmark links may require permission. Do not promise public accessibility or substitute guessed contents if they cannot be opened. The public skill contains only the scoped summary above, not private raw artifacts.

## Official references for implementation verification

- AIDP overview: https://docs.couchbase.com/ai/get-started/intro.html
- Couchbase pricing: https://www.couchbase.com/pricing/
- Capella billing: https://docs.couchbase.com/cloud/billing/billing.html
- Vercel pricing: https://vercel.com/pricing
- Vercel function limits: https://vercel.com/docs/functions/limitations

These are authoritative places to verify current product behavior. This skill does not freeze their contents or guarantee a particular service/model is available in an account.

## Claims to avoid and useful replacements

| Avoid | Use |
|---|---|
| "Compete is already live on all AIDP layers." | "The design shows the flow; the integrated backend still needs verification." |
| "Three users are proven." | "Three concurrent users are the pilot acceptance target." |
| "It costs $300, capped." | "About $300 is a planning target pending a complete configuration quote and implemented controls." |
| "Repeated jobs cost nothing." | "Valid reuse avoids a new run; baseline hosting and reads still have costs." |
| "S3 ingestion passed." | "Upload and readback passed; native ingestion remains unverified." |
| "Memory improves answer accuracy." | "Use memory for user context and test incremental value separately." |
| "The search winner is known." | "The current comparison is unfinished." |
| "100 calls always fit in Vercel." | "Measure chunk duration and use durable scheduling and checkpoints." |
| "All errors are product limits." | "Separate harness, configuration, retrieval, model and service failures." |
| "A citation means the answer is correct." | "Verify that the cited passage actually supports the claim." |

## Updating the briefing

A maintainer should update this evidence register first, with date, source and limitations, then revise affected layers and regenerate the single-file edition. Keep old outcomes in source reports. Do not replace an unknown with a desired outcome.

If an assistant has no browsing or connected tools, it can still answer from this snapshot. It should say the snapshot date when asked about current status, exact price or feature availability. Never claim continuous monitoring.
