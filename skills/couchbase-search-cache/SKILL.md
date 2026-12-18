---
name: couchbase-search-cache
description: Build and evaluate source-linked Couchbase retrieval on a user's own corpus, with optional scoped exact caching.
---

# Search your data

For the included JSON/CSV importer use [Own data](../couchbase-bring-your-data/SKILL.md). Preserve source ID, selected text, access scope, source revision and genuine event dates. Do not infer event dates from ingestion time. Keep expected answers out of retrieval and memory construction.

For standalone index selection and setup, follow [Vector Search router](../couchbase-vector-search-suite/SKILL.md). Verify the selected index, its query path and embedding compatibility. The bundled native Search adapter is specific to the Search Service. Scope candidate search and original-record fetches before ranking. Fetch and verify cited sources; unknown or foreign IDs are errors, not fallback evidence. Give the reader source text as untrusted data and require abstention when evidence is absent.

Measure native search, embedding, application ranking, queueing and full answer latency separately. Fast database lookup does not prove fast model answers. Freeze a representative question set and measure repeat variation before claiming an improvement. Include unsupported questions, version/date conflicts and access-boundary cases. Do not tune on the final evaluation set.

The bundled importer currently validates exactly 512 embedding dimensions. Verify the selected model's actual output dimension before live import. A 1024-dimensional model requires a reviewed adapter/index configuration change and matching tests; do not pad, truncate or label the existing adapter compatible without that work.

The bundled adapter uses top four candidates and a 0.5 cosine threshold as starter settings, not universal defaults or measured quality guarantees. Its offline tests verify mechanics, not a customer's workload. Historical benchmark results and expert evaluation packages are not bundled in this introductory suite.

Choose a retrieval baseline by question type: start with dense vectors for natural-language questions and keyword search for codes or exact terms. Use key-value or SQL lookup when the exact record ID is known. Treat merged search as a candidate for genuinely mixed workloads, not an automatic upgrade. Compare a vector-weighted merge on frozen representative questions before recommending it; retain keyword-only and vector-only baselines. The measured 300K workload favored vectors for natural questions, but that does not establish a universal ranking or answer-quality guarantee. See [measured retrieval choices](../couchbase-aidp-suite/references/retrieval-evidence.md).

If requests repeat, evaluate [Cache](../couchbase-cache/SKILL.md) separately. Memory supplements persistent user context; it is not a general replacement for document retrieval.

For keyword versus vector, merged ranks and BQ with full-vector rescoring, read [Layer decisions](../couchbase-aidp-suite/references/layer-decisions.md) and [Evaluation](../couchbase-evaluation/references/protocol.md). Preserve exact codes and tenant filters. Do not claim preview support, native fusion or memory reductions without verifying the actual service and measuring the corresponding workload.
