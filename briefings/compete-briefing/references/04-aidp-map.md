# 4. Where AIDP fits

This is the proposed application mapping. Current service availability, region, model catalog, prerequisites and pricing must be checked in the target account before implementation. Product reference: https://docs.couchbase.com/ai/get-started/intro.html

## Responsibility map

| Layer | Compete job | When to add | What it does not prove or replace |
|---|---|---|---|
| Couchbase storage and exact lookup | Store evidence, jobs, results; retrieve known identifiers | Pilot | A correct ID lookup is not a PDF ingestion or semantic retrieval test |
| Search, including evaluated vector retrieval | Find relevant authorized evidence | Pilot, based on the question type | A nearest neighbor is not automatically a correct or permitted answer |
| Model Service | Generate source-grounded answers and optionally grade/evaluate | Pilot | Model quality, capacity and total latency still require testing |
| Agent Tracer | Persist execution traces for troubleshooting | Pilot | Traces alone are not usage invoices or a security policy |
| Workflows / vectorization | Managed ingestion and preparation where supported | Team, after prerequisites pass | S3 upload success is not native Workflow ingestion success |
| AI Functions | Classify or summarize rows through the supported SQL path | Team, if useful and validated | Completed calls do not prove summary quality or unlimited load capacity |
| MCP Server and scoped tools | Access current records or perform permitted actions | When a specific agent tool is needed | Tool descriptions do not enforce database authorization |
| Agent Memory | Preserve user preferences/context across sessions | Optional | Not a substitute for document search or guaranteed answer improvement |
| Agent Catalog | Shared governance of prompts/tools where appropriate | Later, if justified | Not proof that all teams' assets are already governed |

Search and storage are foundational Couchbase capabilities used by the AIDP application. Do not imply every layer is one endpoint, one bundled price, or a single automatically connected service.

## Application-owned responsibilities

The app must still implement identity, user/record authorization, admission control, queueing, budget reservations, result fingerprints, freshness rules, review and publication. It also decides when to retrieve, when to call a model, when to refuse and when a tool action is allowed.

AIDP can provide managed capabilities. It does not remove the need to build a reliable application around them.

## Retrieval before generation

For a known report ID, use exact lookup and check access. For terminology, keyword retrieval may be appropriate. For meaning-based questions, evaluate vectors and potentially merged retrieval. Preserve source IDs and text/version hashes. Apply access constraints before evidence reaches the model and verify returned sources again.

Keep retrieval evaluation separate from answer evaluation. A wrong answer may result from missing evidence, bad evidence selection, a reader error or a scorer defect. Diagnose the layer before claiming a product limit.

## Model choice

Use the least expensive model that meets the agreed quality and safety requirements on the same tasks. Keep the selected model and settings in each result. A stronger model can be used for difficult cases, but escalation must be explicit, measured and budgeted.

Do not promise a specific named model or price based on old experiments. Availability and rates can change by region. The briefing's benchmarks do not establish today's catalog.

## AI Functions

This path invokes AI through SQL on the cluster, with the function bound to an approved AIDP model. The plan's AIDP rule allows that bound path; it does not require every inference request to originate as a direct Model Service HTTP call.

Readiness must include a real authorized SQL call, not just a console health badge. Freeze the dataset, task and grading before scale testing. Report call completion, accuracy, summary quality and latency separately.

## Memory

Memory is useful when Compete must remember a user's preferences or prior context. The reader should understand that recalled notes come from previous interactions, rather than treating them as unexplained text.

Evaluate new-session recall, corrections, forgetting and isolation. Keep those mechanics separate from answer quality and from the question of whether memory provides incremental value over already available evidence. The pilot can function without memory.

## Tools and actions

Begin with read-only tools unless a verified use case requires writing. For writes, enforce scope and policy in code and database permissions, validate exact identifiers and only declare success from a verified receipt. A model's "done" is not a receipt. Handle retries so a timeout does not duplicate an action.

## Traces and usage

Join request IDs, model calls, retrieval, tools and result records. Redact sensitive content. Record tokens if returned, price version, estimated cost, errors and retries. Check remote trace persistence rather than treating a local log as proof.

Internal providers used by managed services must be disclosed where applicable. Routing application calls through AIDP does not establish that every internal provider is Couchbase-hosted.

## Savings hypothesis

AIDP is the proposed managed foundation; savings are not assumed simply from using it. Measure exact reuse, smaller context, incremental embedding and appropriate model choice against equal quality gates. Include infrastructure, storage, provider usage and failed attempts. Semantic caching requires separate quality evidence.
