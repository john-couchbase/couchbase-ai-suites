# Plan a workload test

## First, identify the operation

If the goal is unclear, ask **“What should each system do for one request, and what will you measure?”** Use the systems, workload and constraints the user describes. Ask only the next missing question. A product name alone cannot tell you which operation to test.

For a memory versus vector comparison, explain that vector retrieval finds nearby items, while Agent Memory stores, updates and recalls facts across sessions. A memory service may use retrieval internally. Ask whether the user wants search performance, memory behavior or both. For both, write two plans with separate results.

| User's goal | Continue with | Compare |
|---|---|---|
| Find similar documents or items | [Search](../../couchbase-search-cache/SKILL.md) | Retrieval time and throughput at matched recall |
| Remember or correct a fact | [Agent Memory](../../couchbase-agent-memory/SKILL.md) | Write, recall in a new session, correction, deletion and isolation between users |
| Find exact terms or combine methods | [Search](../../couchbase-search-cache/SKILL.md) | Relevance for the same judged queries, filters and ranking rules |
| Fetch a record or run SQL | Confirm the lookup or query plan | Correctness, throughput and tail latency at the same selectivity and durability |
| Assess a complete answer or workflow | [Evaluation](../../couchbase-evaluation/SKILL.md) | End-to-end correctness and latency, broken down by step |

Keep the selected operation and route back to that specialist once the plan is defined. Keep planning offline unless a live run is authorized.

## Ask about scale before sizing

- **How much data?** Separate source records, chunks, vectors, users and requests. Ask about record size, vectors per record, dimensions and representation where relevant.
- **How much traffic?** Get the read/write mix, update rate, peak concurrent clients and requests per second. Separate total requests from a sustained rate.
- **What counts as success?** Agree on the quality floor, throughput, latency percentile, error ceiling, availability and budget together.

Leave unspecified node counts, hardware tiers and performance projections open. Consult [Capella sizing guidance](https://docs.couchbase.com/cloud/clusters/sizing.html) and the user's actual configuration. A single-node test describes that configuration only. Ask for a representative pilot or a sizing review before projecting capacity beyond [what we tested](tested-scope.md).

## Checklist for a fair comparison

- [ ] Define the same operation, start and stop times for each system. Time indexing, embedding, retrieval, model generation and full application requests separately.
- [ ] Freeze the same authorized corpus and query set. For vector search reuse identical document and query embeddings, preprocessing, dimensions, metric, filters and top K. Record hashes and ground truth. Keep tuning queries separate from scored queries.
- [ ] Pick the comparison basis in advance, such as equal cost, equal resources or equal service targets. Match regions, client placement, durability and availability requirements. Record differences and client bottlenecks.
- [ ] For a distributed Search Service test, run Search on dedicated nodes in its own service group. If unavailable, disclose co-location as a constraint. For SQL++ vector indexes, verify the plan and document Index and Query placement instead. See [service groups](https://docs.couchbase.com/cloud/clusters/databases.html) and [vector index guidance](https://docs.couchbase.com/cloud/vector-index/vector-index-best-practices.html).
- [ ] Record both configurations before testing. Include versions, nodes and services, CPU, RAM, storage, I/O, replicas, index definitions, build options, quantization, query parameters, client versions, concurrency, timeouts, retries and cache state. Keep sanitized settings and defaults with each run.
- [ ] Check [readiness](../../couchbase-readiness/SKILL.md). Verify the indexed count and known results. Warm up each system with the same policy and exclude warm-up from measurements. Report cold runs separately. Repeat steady runs and vary one factor at a time.
- [ ] Compare speed at equal accuracy. For vector search, measure recall at K against exact neighbors. Agree on a tolerance first, then compare throughput and p50/p95/p99 latency only at matched recall. If the ranges do not overlap, report separate curves and withhold a winner. For other tasks match the appropriate correctness measure.
- [ ] Keep timeouts and errors in the denominator. Record build time, saturation, cost and run-to-run variation. Stop at the authorized limits. Use the [evaluation protocol](../../couchbase-evaluation/references/protocol.md) for scoring.

## Optional offline check

Copy [workload.json](../assets/workload.json) outside Git for each setup. Leave unknowns null. Use positive numeric values and integer counts. Supported operation labels include `vector_search`, `agent_memory`, `hybrid_search`, `text_search`, `sql` and `key_value`. Record observed `recall_at_k` as a fraction from 0 to 1 only after measurement. Put the intended threshold in `quality_goal`. Use `settings_id` to identify the complete sanitized configuration. Use shared aliases for the same corpus, query set and embeddings. Use short descriptions for other fields. Keep credentials, raw records and private URLs out of the worksheet.

From the operations skill folder run the [local checker](../scripts/review_workload.py) with the target and optionally a baseline.

```sh
python3 scripts/review_workload.py /path/to/target.json --baseline /path/to/measured.json
```

For fixed-width vectors enter bits per component, such as 32 for Float32. Leave this null for variable-length encodings. The estimate rounds each vector up to whole bytes. Account separately for documents, metadata, index overhead, copies and build space. Avoid counting embedded fields twice. The checker cannot verify evidence, provision infrastructure or certify capacity.

## Return the decision

Summarize the operation and proposed test, measured evidence and its limits, any comparison blockers, then the next question or smallest useful pilot. Label estimates separately from measurements. If the user only needs a plan, stop there.
